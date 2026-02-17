from typing import List
from pydantic import BaseModel
from langchain_core.output_parsers.pydantic import PydanticOutputParser
from langchain_core.prompts import PromptTemplate

class RiskAssessment(BaseModel):
    severity_level: str
    critical_findings: List[str]
    recommended_actions: List[str]

risk_parser = PydanticOutputParser(pydantic_object=RiskAssessment)

risk_prompt = PromptTemplate(
    template="""
Extract risk assessment from the medical report.
Return ONLY valid JSON. Every string must be in double quotes.
No extra text outside JSON.

Fields:
- severity_level (string: low, medium, high)
- critical_findings (list of strings)
- recommended_actions (list of strings)

Medical Report:
{report}
""",
    input_variables=["report"],
)
