from pathlib import Path
import shutil
import uuid

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from document_parser import extract_pdf_pages
from chunker import chunk_pages
from vector_store import ContractVectorStore
from graph import review_graph


app = FastAPI(
    title ="Multi-Agent Legal Contract Review API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = Path("../data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@app.get("/")
def root():
    return {
        "Message": "Legal Contract Review API is running"
    }


@app.post("/review")
async def review_contract(file: UploadFile = File(...)):
    #1. Validate PDF
    if not file.filename.lower().endswith(".pdf"):
        return{
            "error": "Only PDF files re supported"
        }

    #2. Generate unique filename
    file_id = str(uuid.uuid4())

    file_path=UPLOAD_DIR/f"{file_id}.pdf"

    #3. Save Uploaded PDF
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    #4. Extract PDF text
    pages = extract_pdf_pages(str(file_path))

    #5. Chunk Document
    chunks=chunk_pages(pages)

    #6. Build vector database
    vector_store = ContractVectorStore()
    vector_store.build_index(chunks)

    #7. Run ulti-agent Langraph
    final_state= review_graph.invoke(
        {
            "vector_store":vector_store,
            "clause_findings":[],
            "risk_findings": [],
            "report":None
        }
    )

    #8. Convert Pydantic objects into JSON-friendly dictionaries

    clauses = [
        finding.model_dump()
        for finding in final_state["clause_findings"]
    ]

    risks=[
        finding.model_dump()
        for finding in final_state["risk_findings"]
    ]

    report = final_state["report"].model_dump()

    return{
        "filename": file.filename,
        "clauses":clauses,
        "risks":risks,
        "report":report
    }