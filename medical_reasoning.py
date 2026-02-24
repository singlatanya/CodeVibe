def suggest_treatment(symptoms):
    
    symptoms = symptoms.lower()

    if "fever" in symptoms and "cough" in symptoms:
        return {
            "diagnosis": "Possible Viral Infection",
            "drug": "Paracetamol",
            "dosage": 500
        }

    elif "infection" in symptoms:
        return {
            "diagnosis": "Bacterial Infection",
            "drug": "Amoxicillin",
            "dosage": 500
        }

    elif "pain" in symptoms:
        return {
            "diagnosis": "General Pain",
            "drug": "Paracetamol",
            "dosage": 650
        }

    else:
        return {
            "diagnosis": "Unknown Condition",
            "drug": None,
            "dosage": None
        }