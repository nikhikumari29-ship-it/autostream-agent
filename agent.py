from intent import detect_intent
from tools import mock_lead_capture
from rag import load_data, retrieve_answer

class AutoStreamAgent:
    def __init__(self):
        self.user_data = {}
        self.lead_stage = 0
        self.data = load_data()

    def handle_input(self, user_input):

        if self.lead_stage == 1:
            self.user_data["name"] = user_input
            self.lead_stage = 2
            return "Please enter your email:"

        elif self.lead_stage == 2:
            self.user_data["email"] = user_input
            self.lead_stage = 3
            return "Which platform do you create on? (YouTube/Instagram)"

        elif self.lead_stage == 3:
            self.user_data["platform"] = user_input

            mock_lead_capture(
                self.user_data["name"],
                self.user_data["email"],
                self.user_data["platform"]
            )

            self.lead_stage = 0
            return "🎉 You're all set! Our team will contact you soon."

        intent = detect_intent(user_input)

        if intent == "greeting":
            return "Hi 👋 Welcome to AutoStream! How can I help you?"

        elif intent == "inquiry":
            return retrieve_answer(user_input, self.data)

        elif intent == "high_intent":
            self.lead_stage = 1
            return "Awesome! Let's get you started. What's your name?"

        return "Can you please clarify?"