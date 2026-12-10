
def validate_recommendation(data):

    required_fields = [
        "problem_summary",
        "root_cause_possibilities",
        "troubleshooting_steps",
        "recommended_action",
        "escalation_required",
        "escalation_reason"
    ]

    if not isinstance(data, dict):
        raise ValueError("AI response must be a JSON object")

    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing field: {field}")

    if not isinstance(data["problem_summary"], str):
        raise ValueError("Invalid problem summary")

    if not isinstance(data["root_cause_possibilities"], list):
        raise ValueError("Invalid root causes")

    if not isinstance(data["troubleshooting_steps"], list):
        raise ValueError("Invalid troubleshooting steps")

    if not isinstance(data["recommended_action"], str):
        raise ValueError("Invalid recommended action")

    if not isinstance(data["escalation_required"], bool):
        raise ValueError("Invalid escalation value")

    if not isinstance(data["escalation_reason"], str):
        raise ValueError("Invalid escalation reason")

    return data