from langchain_openai  import ChatOpenAI
from pydantic import BaseModel 
from typing import Optional
from pathlib import Path
from dotenv import load_dotenv


#BASE_DIR = Path(__file__).resolve().parent.parent.parent
#ENV_PATH = BASE_DIR / ".env"

#load_dotenv(ENV_PATH)

load_dotenv("../.env")

class ClauseFinding(BaseModel):
    clause:str
    found: bool
    summary:str
    evidence:str
    page:Optional[int]


llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature = 0
)

def analyze_clause(clause_name:str, retireved_chunks: list[dict])-> ClauseFinding:

    context = "\n\n".join(
        [
            f"Page {chunk['page']}:\n{chunk['text']}"

            for chunk in retireved_chunks
        ]
    )

    structured_llm = llm.with_structured_output(ClauseFinding)

    prompt = f"""
        You are a contract clause extraction assistant.

    Your task is to analyze the supplied contract excerpts and determine
    whether they contain a {clause_name} clause.

    Rules:
    - Use ONLY the supplied contract text.
    - Do not invent information.
    - If the clause is not present, set found to false.
    - Keep the summary concise.
    - Copy a short supporting passage into evidence.
    - Return the page number where the evidence appears.
    - If no clause is found, page should be null.

    CONTRACT EXCERPTS:

{context}
"""

    return structured_llm.invoke(prompt)


    