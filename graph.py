from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from agents.clause_agent import analyze_clause
from agents.risk_agent import analyze_risk
from agents.report_agent import generate_report


class ReviewState(TypedDict):
    vector_store: object
    clause_findings: list
    risk_findings: list
    report: object

CLAUSES = [
    "Termination",
    "Indemnification",
    "Limitation of Liability",
    "Confidentiality",
    "Governing Law",
    "Payment Terms"
]


def clause_node(state: ReviewState):
    findings=[]

    for clause_name in CLAUSES:
        retrieved_chunks = state["vector_store"].search(
            f"{clause_name} clause rights obligations",
            k=3
        )
        finding = analyze_clause(
        clause_name,
        retrieved_chunks
        )

        findings.append(finding)

    

    return {
        "clause_findings":findings
    }

def risk_node(state:ReviewState):

    risks = []

    for finding in state["clause_findings"]:
        risk=analyze_risk(finding)
        risks.append(risk)

    return {
        "risk_findings":risks
    }

def report_node(state: ReviewState):
    report = generate_report(
        state["clause_findings"],
        state["risk_findings"]
    )

    return {
        "report":report
    }



builder = StateGraph(ReviewState)

builder.add_node("clause_agent", clause_node)
builder.add_node("risk_agent", risk_node)
builder.add_node("report_agent", report_node)

builder.add_edge(START, "clause_agent")
builder.add_edge("clause_agent", "risk_agent")
builder.add_edge("risk_agent", "report_agent")
builder.add_edge("report_agent", END)

review_graph = builder.compile()