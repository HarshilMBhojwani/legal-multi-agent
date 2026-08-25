from document_parser import extract_pdf_pages
from chunker import chunk_pages
from dotenv import load_dotenv
from vector_store import ContractVectorStore
import os
from graph import review_graph

load_dotenv("../.env")


pages = extract_pdf_pages("C:/Users/harsh/legal-multi-agent/data/fictional_7_page_legal_services_contract_final.pdf")
chunks = chunk_pages(pages)

print("Number of pages:", len(pages))
print("Chunks:", len(chunks))

'''
for page in pages[:2]:
    print("\nPage:", page["page"])

    print(page["text"][:500])



for chunk in chunks[:3]:
    print("\n--------------------")
    print("Chunk ID:", chunk["chunk_id"])
    print("Page:", chunk["page"])
    print(chunk["text"][:500])

'''

vector_store = ContractVectorStore()

vector_store.build_index(chunks)


#results = vector_store.search(
 #   "What are the termination conditions?",
  #  k=3

#)



final_state=review_graph.invoke(
    {
    "vector_store":vector_store,
    "clause_findings":[],
    "risk_findings":[],
    "report": None
    }
)

print("\n ==========================Contract Review================================")

for clause, risk in zip(
        final_state["clause_findings"],
        final_state["risk_findings"]
):

    print("\n--------------------------------")
    print("Clause:", clause.clause)
    print("Found:", clause.found)
    print("Summary:", clause.summary)
    print("Page:", clause.page)

    print("Risk:", risk.risk)
    print("Reason:", risk.reason)
    print("Recommendation:", risk.recommendation)

report = final_state["report"]
print("\n=============Executive Summary=================")
print(report.executive_summary)

print("\nHIGH:", report.high_risk_count)
print("Medium:", report.medium_risk_count)
print("LOW:", report.low_risk_count)

print("\nTOP CONCERNS")

for concern in report.top_concerns:
    print("-", concern)

'''
for result in results:
    print("\n------------------------")
    print("Page:", result["page"])
    print("Chunk:", result["chunk_id"])
    print(result["text"][:700])



results = vector_store.search(
    "termination clause termination rights notice",
    k=3
)

finding = analyze_clause(
    "Termination",
    results
)

#print("\nCLAUSE AGENT RESULT")
#print(finding)

risk = analyze_risk(finding)

print("\nRisk Agent Result")
print("Clause:",risk.clause)
print("Risk:", risk.risk)
print("Reason:", risk.reason)
print("Recommendation:",risk.recommendation)
print("Page", risk.page)


'''
