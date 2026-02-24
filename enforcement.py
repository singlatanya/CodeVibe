import json
from patient_loader import load_patient, create_patient


def load_policy():
    with open("policy.json", "r") as f:
        return json.load(f)


def validate_intent(intent, policy):

    # Check allowed action
    if intent.get("action") not in policy.get("allowed_actions", []):
        return False, "Action not allowed by policy"

    # If prescription, apply drug rules
    if intent.get("action") == "suggest_prescription":

        drug = intent.get("drug")
        dosage = intent.get("dosage")
        patient_id = intent.get("patient_id")

        if not drug or not dosage:
            return False, "Missing drug or dosage"

        # Restricted drug check
        if drug in policy.get("restricted_drugs", []):
            return False, f"{drug} is restricted"

        # Dosage check
        max_dosage = policy.get("max_dosage", {}).get(drug)
        if max_dosage and dosage > max_dosage:
            return False, f"Dosage exceeds limit for {drug}"

        # Patient check
        patient = load_patient(patient_id)

        if not patient:
            patient = create_patient(patient_id)

        # Allergy check
        if drug in patient.get("allergies", []):
            return False, f"Patient allergic to {drug}"

    return True, "Allowed"