from langchain_core.output_parsers.string import StrOutputParser
from langchain_core.prompts import PromptTemplate

summary_parser = StrOutputParser()

summary_prompt = PromptTemplate(
    template="""
Create a concise doctor-friendly summary from the medical report.
Output plain string only, no JSON, no extra text.

Medical Report:
{report}
""",
    input_variables=["report"],
)
