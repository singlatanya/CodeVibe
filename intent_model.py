import re

ALLOWED_DRUGS = ["Amoxicillin", "Paracetamol", "Morphine", "Fentanyl"]

def extract_patient_id(text):
    match = re.search(r'\bP\d+\b', text, re.IGNORECASE)
    if match:
        return match.group().upper()
    return None

def extract_dosage(text):
    match = re.search(r'(\d+)', text)
    if match:
        return int(match.group())
    return None

def extract_drug(text):
    for drug in ALLOWED_DRUGS:
        if drug.lower() in text:
            return drug
    return None

def parse_intent(user_input):
    user_input = user_input.lower().strip()
    intent = {}

    if "prescribe" in user_input:
        intent["action"] = "suggest_prescription"
        intent["drug"] = extract_drug(user_input)
        intent["dosage"] = extract_dosage(user_input)
        intent["patient_id"] = extract_patient_id(user_input)

    elif "has" in user_input or "symptom" in user_input:
        intent["action"] = "analyze_symptoms"
        intent["patient_id"] = extract_patient_id(user_input)
        intent["symptoms"] = user_input

    elif "diagnosis" in user_input:
        intent["action"] = "suggest_diagnosis"
        intent["patient_id"] = extract_patient_id(user_input)

    elif "transcribe" in user_input:
        intent["action"] = "transcribe"
        intent["patient_id"] = extract_patient_id(user_input)

    else:
        intent["action"] = "unknown"

    return intent