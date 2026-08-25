from pathlib import Path
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI

load_dotenv("../.env")


class ContractReport(BaseModel):
    executive_summary:str
    high_risk_count:int
    medium_risk_count:int
    low_risk_count:int
    top_concerns: list[str]


llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature = 0
)

def generate_report(clause_findings, risk_findings)-> ContractReport:
    structured_llm = llm.with_structured_output(ContractReport)

    findings_text=""

    for clause, risk in zip(clause_findings, risk_findings):
        findings_text+=f"""
Clause: {clause.clause}
Found: {clause.found}
Summary: {clause.summary}
Page: {clause.page}

Risk: {risk.risk}
Reason: {risk.reason}
Recommendation: {risk.recommendation}

----
"""

    prompt =f"""
You are a contract review reporting assistant.

Create a concise executive summary from the findings below.

Rules:
- Do not invent information.
- Count HIGH, MEDIUM, and LOW risks accurately.
- Identify the most important concerns.
- Keep the executive summary concise.
- Do not provide definitive legal advice.
- Base the report only on the supplied findings.

CONTRACT FINDINGS:

{findings_text}
"""

    return structured_llm.invoke(prompt)