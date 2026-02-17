from patient_parser import patient_parser, patient_prompt, PatientInfo
from risk_parser import risk_parser, risk_prompt, RiskAssessment
from summary_parser import summary_parser, summary_prompt
from utils import extract_json
import json
import ollama

# --------------------------
# Example Medical Report
# --------------------------
medical_report = """
Patient Name: John Doe
Age: 45
Gender: Male
Diagnosis: Type 2 Diabetes, Hypertension
Prescribed Medications: Metformin 500mg, Lisinopril 10mg
Critical Findings: Elevated blood sugar, high blood pressure
Recommended Actions: Regular insulin monitoring, reduce salt intake, exercise
"""

# --------------------------
# Helper: Ollama generate
# --------------------------
def get_ollama_response(prompt_text: str) -> str:
    result = ollama.generate(model="llama2", prompt=prompt_text)
    return result["response"]

# --------------------------
# 1️⃣ Extract Patient Info
# --------------------------
patient_output = get_ollama_response(patient_prompt.format(report=medical_report))
patient_json_str = extract_json(patient_output)

try:
    patient_dict = json.loads(patient_json_str)  # convert string → dict
    patient_info = PatientInfo.model_validate(patient_dict)  # Pydantic v2
    print("Patient Info:", patient_info.model_dump_json(), "\n")
except Exception as e:
    print("⚠ Failed to parse PatientInfo:", e)

# --------------------------
# 2️⃣ Extract Risk Assessment
# --------------------------
risk_output = get_ollama_response(risk_prompt.format(report=medical_report))
risk_json_str = extract_json(risk_output)

try:
    risk_dict = json.loads(risk_json_str)
    risk_info = RiskAssessment.model_validate(risk_dict)
    print("Risk Assessment:", risk_info.model_dump_json(), "\n")
except Exception as e:
    print("⚠ Failed to parse RiskAssessment:", e)

# --------------------------
# 3️⃣ Doctor-Friendly Summary
# --------------------------
summary_output = get_ollama_response(summary_prompt.format(report=medical_report))
summary_text = summary_parser.parse(summary_output)
print("Doctor-Friendly Summary:", summary_text)
