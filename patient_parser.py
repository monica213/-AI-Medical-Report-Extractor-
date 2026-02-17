from typing import List
from pydantic import BaseModel
from langchain_core.output_parsers.pydantic import PydanticOutputParser
from langchain_core.prompts import PromptTemplate  # <-- This fixes your error

class Medication(BaseModel):
    name: str
    dose: str

class PatientInfo(BaseModel):
    patient_name: str
    age: int
    gender: str
    diagnosis: List[str]
    prescribed_medications: List[Medication]

patient_parser = PydanticOutputParser(pydantic_object=PatientInfo)

patient_prompt = PromptTemplate(
    template="""
Extract patient information from the medical report.
Return ONLY valid JSON. Every string (including dose and diagnosis) must be in double quotes.
No extra text outside JSON.

Fields:
- patient_name (string)
- age (int)
- gender (string)
- diagnosis (list of strings)
- prescribed_medications (list of objects with 'name' and 'dose' as strings)

Medical Report:
{report}
""",
    input_variables=["report"],
)
