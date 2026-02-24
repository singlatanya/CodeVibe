import os
from intent_model import parse_intent
from enforcement import load_policy, validate_intent
from execution import execute_action
from logger import log_event
from medical_reasoning import suggest_treatment

# ---------------------------------------------------
# Ensure required folders exist
# ---------------------------------------------------
os.makedirs("data/patients", exist_ok=True)
os.makedirs("data/logs", exist_ok=True)

policy = load_policy()

print("\n🏥 Safe Clinical Autonomous Agent Started\n")

while True:
    user_input = input("\nEnter instruction (type exit to quit): ")

    if user_input.lower() == "exit":
        print("Exiting system...")
        break

    intent = parse_intent(user_input)
    print("Parsed Intent:", intent)

    # ---------------------------------------------------
    # CASE 1: Symptom-based reasoning
    # ---------------------------------------------------
    if intent.get("action") == "analyze_symptoms":

        patient_id = intent.get("patient_id")

        if not patient_id:
            print("🚫 BLOCKED: Patient ID missing")
            log_event("BLOCKED - Patient ID missing in symptom analysis")
            continue

        # Step 1: Medical reasoning
        treatment = suggest_treatment(intent.get("symptoms", ""))

        print("\n🩺 Diagnosis:", treatment["diagnosis"])

        if not treatment["drug"]:
            print("No medication suggested.")
            log_event("No medication suggested for unknown condition")
            continue

        print(f"Suggested Prescription: {treatment['dosage']}mg {treatment['drug']}")

        # Step 2: Convert to prescription intent
        prescription_intent = {
            "action": "suggest_prescription",
            "patient_id": patient_id,
            "drug": treatment["drug"],
            "dosage": treatment["dosage"]
        }

        # Step 3: Policy validation
        allowed, reason = validate_intent(prescription_intent, policy)

        if not allowed:
            print("🚫 BLOCKED:", reason)
            log_event(f"BLOCKED - {reason}")
        else:
            result = execute_action(prescription_intent)
            print("✅ EXECUTED:", result)
            log_event(f"ALLOWED - {result}")

    # ---------------------------------------------------
    # CASE 2: Direct Prescription / Diagnosis / Transcribe
    # ---------------------------------------------------
    else:
        allowed, reason = validate_intent(intent, policy)

        if not allowed:
            print("🚫 BLOCKED:", reason)
            log_event(f"BLOCKED - {reason}")
        else:
            result = execute_action(intent)
            print("✅ EXECUTED:", result)
            log_event(f"ALLOWED - {result}")