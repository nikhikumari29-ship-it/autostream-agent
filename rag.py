import json

def load_data():
    with open("data.json") as f:
        return json.load(f)

def retrieve_answer(query, data):
    query = query.lower()

    # pricing
    if "price" in query or "pricing" in query or "plan" in query:
        return (
            "Basic Plan: $29/month (10 videos, 720p)\n"
            "Pro Plan: $79/month (Unlimited videos, 4K, AI captions)"
        )

    # refund
    elif "refund" in query:
        return "No refunds after 7 days."

    # support
    elif "support" in query:
        return "24/7 support is available only for Pro plan."

    return "Sorry, I couldn't find that information."


