# Multi-Agent Legal Contract Review

A simple full-stack AI application that reviews legal contracts using **React, FastAPI, FAISS, OpenAI, and LangGraph**.

The system uploads a PDF contract, finds important clauses, analyzes potential risks, and returns a structured summary.

> This project is for educational purposes and does not provide legal advice.

## What the App Does

The system checks contracts for:

* Termination
* Indemnification
* Limitation of Liability
* Confidentiality
* Governing Law
* Payment Terms

For each clause, it returns:

```text
Clause
Found / Not Found
Summary
Risk Level
Reason
Recommendation
Page Number
```

It also creates an overall executive summary.

## Architecture

```text
User uploads PDF
       ↓
React Frontend
       ↓
FastAPI Backend
       ↓
PDF Text Extraction
       ↓
Text Chunking
       ↓
Embeddings
       ↓
FAISS Retrieval
       ↓
LangGraph
   ↓       ↓       ↓
Clause   Risk    Report
Agent    Agent   Agent
       ↓
JSON Response
       ↓
React displays results
```

## Tech Stack

**Frontend**

* React
* Vite
* JavaScript

**Backend**

* Python
* FastAPI
* Pydantic

**AI**

* OpenAI
* LangGraph
* LangChain
* FAISS

**PDF Processing**

* PyMuPDF

## Project Structure

```text
legal-multi-agent/
│
├── backend/
│   ├── agents/
│   │   ├── clause_agent.py
│   │   ├── risk_agent.py
│   │   └── report_agent.py
│   │
│   ├── main.py
│   ├── graph.py
│   ├── document_parser.py
│   ├── chunker.py
│   └── vector_store.py
│
├── frontend/
│   └── src/
│       └── App.jsx
│
├── data/
├── .env
└── README.md
```

## How It Works

### 1. PDF Extraction

The user uploads a PDF through the React frontend.

FastAPI receives the file and PyMuPDF extracts the text page-by-page.

```text
PDF
 ↓
Page 1 text
Page 2 text
Page 3 text
...
```

The page number is kept so the AI can show where a clause was found.

### 2. Chunking

Each page is divided into smaller pieces called **chunks**.

```text
Large page
   ↓
Chunk 1
Chunk 2
Chunk 3
```

This makes the document easier to search.

### 3. Embeddings

Each chunk is converted into a numerical vector using an embedding model.

```text
Contract text
     ↓
Embedding Model
     ↓
[0.12, -0.34, 0.51, ...]
```

The vector represents the meaning of the text.

### 4. FAISS Search

The vectors are stored in FAISS.

When searching for something like:

```text
"termination clause"
```

the question is also converted into a vector.

FAISS finds the most similar contract chunks.

```text
Question
   ↓
Embedding
   ↓
FAISS
   ↓
Most relevant paragraphs
```

This is the retrieval part of **RAG**.

### 5. Clause Agent

The Clause Agent receives the relevant paragraphs and determines whether a clause exists.

Example:

```text
Clause: Termination
Found: True
Summary: Either party may terminate with 30 days notice.
Page: 6
```

The Clause Agent focuses only on extracting facts from the contract.

### 6. Risk Agent

The Risk Agent receives the Clause Agent result.

It assigns:

```text
LOW
MEDIUM
HIGH
```

and explains why.

Example:

```text
Risk: MEDIUM

Reason:
Either party can terminate the agreement with 30 days notice.

Recommendation:
Review whether the notice period is sufficient.
```

### 7. Report Agent

The Report Agent combines all clause and risk findings.

It creates:

```text
Executive Summary

High Risks: 1
Medium Risks: 3
Low Risks: 2

Top Concerns:
- Limitation of Liability
- Termination rights
```

## Why LangGraph?

LangGraph controls the order in which the agents run.

```text
START
  ↓
Clause Agent
  ↓
Risk Agent
  ↓
Report Agent
  ↓
END
```

LangGraph is the **workflow manager**.

The LLM provides the intelligence.

FAISS provides retrieval.

## Frontend and Backend

The project contains two separate applications.

### Frontend

React runs at:

```text
http://localhost:5173
```

It handles:

* PDF upload
* buttons
* loading state
* displaying results

### Backend

FastAPI runs at:

```text
http://127.0.0.1:8000
```

It handles:

* PDF processing
* embeddings
* FAISS
* LangGraph
* AI agents

They communicate using HTTP.

```text
React
  ↓
POST /review
  ↓
FastAPI
  ↓
AI processing
  ↓
JSON
  ↓
React
```

## Running the Project

### Backend

Activate the Python environment:

```bash
conda activate legal-agent
```

Go to the backend:

```bash
cd backend
```

Start FastAPI:

```bash
uvicorn main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

### Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend:

```text
http://localhost:5173
```

## Environment Variable

Create a `.env` file in the project root:

```text
OPENAI_API_KEY=your_api_key_here
```

Do not upload this file to GitHub.

Add it to `.gitignore`:

```text
.env
__pycache__/
node_modules/
```

## Main Concepts Used

This project demonstrates:

* Large Language Models
* Embeddings
* Vector databases
* Semantic search
* Retrieval-Augmented Generation
* Multi-agent systems
* LangGraph workflows
* Structured LLM output
* FastAPI
* React
* Full-stack AI development

## Future Improvements

Possible additions:

* Ask questions about uploaded contracts
* Compare two contracts
* Add more clause types
* Add OCR for scanned PDFs
* Add user authentication
* Save previous contract reviews
* Add a legal research agent
* Add human lawyer approval before finalizing results

## Disclaimer

This system is designed as an AI-assisted contract review prototype.

AI-generated results may contain errors and should be reviewed by a qualified legal professional.
