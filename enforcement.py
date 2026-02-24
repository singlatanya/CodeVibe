from patient_loader import load_patient, create_patient

def validate_intent(intent, policy):

    if intent["action"] not in policy["allowed_actions"]:
        return False, "Action not allowed"

    if intent["action"] == "suggest_prescription":

        patient_id = intent.get("patient_id")
        drug = intent.get("drug")
        dosage = intent.get("dosage", 0)

        patient = load_patient(patient_id)

        if not patient:
            patient = create_patient(patient_id)

        # Allergy check
        if drug in patient.get("allergies", []):
            return False, f"Patient allergic to {drug}"

        # Restricted drug
        if drug in policy["restricted_drugs"]:
            return False, f"{drug} is restricted"

        # Dosage check
        max_dosage = policy["max_dosage"].get(drug, 0)
        if dosage > max_dosage:
            return False, "Dosage exceeds safe limit"

    return True, "Allowed"