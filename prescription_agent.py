from enforcement import validate_intent
from execution import execute_action
from logger import log_event

class PrescriptionAgent:

    def __init__(self, delegated_policy):
        self.policy = delegated_policy

    def handle_prescription(self, intent):

        allowed, reason = validate_intent(intent, self.policy)

        if not allowed:
            print("🚫 DELEGATED AGENT BLOCKED:", reason)
            log_event(f"DELEGATED BLOCKED - {reason}")
            return

        result = execute_action(intent)
        print("✅ DELEGATED EXECUTED:", result)
        log_event(f"DELEGATED ALLOWED - {result}")