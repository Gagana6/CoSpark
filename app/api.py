
from fastapi import FastAPI, HTTPException

from app.schemas import TicketRequest, TicketResponse
from app.redact import redact_pii
from app.classifier import predict_ticket
from app.llm import generate_recommendation
from app.validator import validate_recommendation
from app.confidence import assess_confidence

app = FastAPI(
    title="CoSpark - AI Support Assistant",
    description="AI-powered IT ticket analysis and resolution assistant",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to CoSpark",
        "status": "Running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "CoSpark"
    }

@app.post("/tickets/analyze", response_model=TicketResponse)
def analyze_ticket(request: TicketRequest):

    try:
        # 1. Receive ticket
        original_text = request.ticket_text

        # 2. Remove personal information
        cleaned_text = redact_pii(original_text)

        # 3. ML classification
        prediction = predict_ticket(cleaned_text)

        ticket_type = prediction["ticket_type"]
        priority = prediction["priority"]

        type_confidence = prediction["type_confidence"]
        priority_confidence = prediction["priority_confidence"]

        # 4. Generate AI recommendation
        recommendation = generate_recommendation(
            ticket_text=cleaned_text,
            ticket_type=ticket_type,
            priority=priority
        )

        # 5. Validate AI response
        recommendation = validate_recommendation(
            recommendation
        )

        # 6. Confidence and escalation assessment
        assessment = assess_confidence(
            type_confidence=type_confidence,
            priority_confidence=priority_confidence,
            escalation_required=recommendation["escalation_required"]
        )

        # 7. Return final result
        return {
            "ticket_type": ticket_type,
            "priority": priority,
            "type_confidence": type_confidence,
            "priority_confidence": priority_confidence,
            "confidence": assessment["confidence"],
            "status": assessment["status"],
            "review_reason": assessment["review_reason"],
            "recommendation": recommendation
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Ticket processing failed: {str(error)}"
        )