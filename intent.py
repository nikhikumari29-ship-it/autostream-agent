def detect_intent(user_input):
    user_input = user_input.lower()

    # High intent FIRST (important)
    if any(x in user_input for x in ["buy", "subscribe", "start", "want"]):
        return "high_intent"

    elif any(x in user_input for x in ["price", "pricing", "plan", "cost"]):
        return "inquiry"

    elif any(x in user_input for x in ["hi", "hello", "hey"]):
        return "greeting"

    return "other"