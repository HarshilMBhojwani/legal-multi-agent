from pathlib import Path
from dotenv import load_dotenv
from typing import Literal

from langchain_openai import ChatOpenAI
from pydantic import BaseModel

load_dotenv("../.env")

class RiskFinding(BaseModel):
    clause: str
    risk: Literal["LOW", "MEDIUM", "HIGH"]
    reason: str
    recommendation:str
    page: int | None


llm = ChatOpenAI(
    model = "gpt-4.1-mini",
    temperature = 0
)


def analyze_risk(clause_finding)-> RiskFinding:

    structured_llm = llm.with_structured_output(RiskFinding)

    prompt = f"""
You are a contract risk review assistant.

Analyze the following extracted contract clause.

Clause:
{clause_finding.clause}

Found:
{clause_finding.found}

Summary:
{clause_finding.summary}

Evidence:
{clause_finding.evidence}

Page:
{clause_finding.page}


Your task:
- Classify the potential contract concern as LOW, Medium or Hight.
- Briefly explain why.
- Suggest what a lawyer may want to review or negotiate.
- Do not provide definative legal advice.
- Base your analysis only on supplied clause information.
- Preserve the source page

If the clause was not found, explain why the absence of the clause may deserve review.
"""


    return structured_llm.invoke(prompt)



