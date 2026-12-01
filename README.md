# AI Resume Analyzer & Career Assistant

## Project Overview

An AI-powered resume analysis and career assistance
application built using Python, Streamlit, Gemini,
LangChain, RAG and MCP.

## Features

- Resume PDF extraction
- Resume analysis
- Job description matching
- Career planning
- Resume improvement
- RAG-based resume retrieval
- ReAct-style MCP tool selection
- JSON analysis history
- PDF report generation

## Technologies

- Python
- Streamlit
- Gemini API
- LangChain
- Scikit-learn
- PyMuPDF
- MCP
- JSON

## Installation

1. Install Python 3.11.
2. Create a virtual environment.
3. Install packages:

   pip install -r requirements.txt

4. Add your Gemini API key to `.env`.

## Run the MCP server

Open a terminal in the project root:

python mcp_server/server.py

## Run the Streamlit application

Open another terminal:

streamlit run app.py

## Run tests

pytest -q

## Storage

The project uses JSON files.
No SQL database or Docker is required.
















Terminal 1 — Start MCP server
python mcp_server/server.py
