
def assess_confidence(
    type_confidence,
    priority_confidence,
    escalation_required
):

    overall_confidence = (
        type_confidence + priority_confidence
    ) / 2

    if escalation_required:
        status = "ESCALATE"
        reason = "AI recommendation indicates escalation."

    elif min(type_confidence, priority_confidence) < 0.55:
        status = "REVIEW"
        reason = "Low ML confidence. Human verification required."

    else:
        status = "PROCESSED"
        reason = "Predictions passed the confidence threshold."

    return {
        "confidence": round(float(overall_confidence), 4),
        "status": status,
        "review_reason": reason
    }