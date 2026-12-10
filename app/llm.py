
import os
import json
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)

def generate_recommendation(ticket_text, ticket_type, priority):

    prompt = f"""
You are an IT support assistant.

Analyze the following support ticket and provide
a clear and practical troubleshooting recommendation.

Ticket:
{ticket_text}

Predicted ticket type: {ticket_type}
Predicted priority: {priority}

Return valid JSON with these fields:
{{
    "problem_summary": "Brief explanation",
    "root_cause_possibilities": ["Possibility 1", "Possibility 2"],
    "troubleshooting_steps": ["Step 1", "Step 2", "Step 3"],
    "recommended_action": "Next action",
    "escalation_required": true,
    "escalation_reason": "Reason or None"
}}

Do not claim that a root cause is confirmed.
If information is insufficient, clearly say so.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=1000,
        response_format={"type": "json_object"}
    )

    result = response.choices[0].message.content

    try:
        return json.loads(result)
    except json.JSONDecodeError:
        return {
            "error": "The AI returned an invalid JSON response",
            "raw_response": result
        }
    