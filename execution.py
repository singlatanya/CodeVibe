import os
from datetime import datetime

def execute_action(intent):

    if intent["action"] == "suggest_diagnosis":
        diagnosis = "Possible viral infection."
        return diagnosis

    if intent["action"] == "suggest_prescription":
        drug = intent.get("drug")
        dosage = intent.get("dosage")

        prescription_text = f"Prescribed {dosage}mg of {drug}"
        
        file_path = f"data/patients/prescription_{datetime.now().timestamp()}.txt"
        with open(file_path, "w") as f:
            f.write(prescription_text)

        return f"Prescription saved to {file_path}"

    if intent["action"] == "transcribe":
        transcript = "Patient reports fever and cough."
        
        file_path = f"data/patients/transcript_{datetime.now().timestamp()}.txt"
        with open(file_path, "w") as f:
            f.write(transcript)

        return f"Transcript saved to {file_path}"

    return "No execution performed"