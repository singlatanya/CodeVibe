import json
import os

def load_patient(patient_id):
    file_path = f"data/patients/{patient_id}.json"

    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            return json.load(f)

    return None


def create_patient(patient_id):
    print("\n⚠️ Patient record not found.")
    print("Please provide medical history.")

    allergies = input("Enter allergies (comma separated, or none): ")
    conditions = input("Enter chronic conditions (comma separated, or none): ")

    patient_data = {
        "allergies": [a.strip() for a in allergies.split(",")] if allergies.lower() != "none" else [],
        "conditions": [c.strip() for c in conditions.split(",")] if conditions.lower() != "none" else []
    }

    os.makedirs("data/patients", exist_ok=True)

    with open(f"data/patients/{patient_id}.json", "w") as f:
        json.dump(patient_data, f, indent=4)

    print("✅ Patient record created successfully.")

    return patient_data 