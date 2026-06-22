# AI Business Systems Python

A practical Python learning and portfolio repository focused on AI business systems — not ML engineering.

## Purpose

This repository documents a project-based learning path for becoming functional in Python for roles like:

- AI Business Systems Analyst
- AI Solutions Analyst
- AI Implementation Analyst
- AI Solutions Engineer
- Forward-Deployed AI generalist

The focus is on prototyping, integrating APIs, cleaning business data, testing AI outputs, automating workflows, and explaining systems to business users.

## What this repo focuses on

- Python basics through real scripts
- Files and folders
- CSV/Excel handling
- JSON
- APIs
- Environment variables and API keys
- Simple automation
- Data cleaning
- OpenAI/Anthropic API calls
- Structured outputs
- RAG basics
- Embeddings basics
- SQL/Postgres basics
- FastAPI basics
- Testing and evaluation scripts
- Logging and error handling
- Git/GitHub workflow
- Clear explanations for business users

## What this repo does not focus on

- Deep learning
- PyTorch/TensorFlow model training
- ML math
- LeetCode-heavy algorithms
- CUDA/GPU work
- Research papers
- Academic CS theory

## Repository structure

```text
01_python_basics/          Beginner Python foundations
02_business_data/          CSV, JSON, Excel, cleaning, validation
03_api_automation/         Requests, APIs, auth, pagination, retries
04_ai_api_projects/        OpenAI/Anthropic calls, structured outputs
05_rag_embeddings/         Chunking, embeddings, retrieval, citations
06_sql_fastapi/            SQL/Postgres basics and FastAPI endpoints
07_professional_workflow/  Git, project structure, logging, tests, evals
portfolio_projects/        Polished business/AI projects
```

## Learning method

Each lesson/project should follow this pattern:

1. Start with a tiny practical script.
2. Explain only the concepts needed for that script.
3. Run it locally.
4. Use terminal output or errors as lesson material.
5. Fix one issue at a time.
6. Gradually upgrade the script into something more realistic.
7. Prefer business examples: contacts, leads, support tickets, invoices, meeting notes, CRM exports, internal docs, and customer feedback.
8. Reinforce the workflow: edit file, save, run script, inspect output, debug.
9. Teach syntax through patterns, not memorization.
10. Turn each strong project into a portfolio artifact.

## Portfolio artifact format

Each polished project should include:

- Business problem
- Requirements
- User stories
- Acceptance criteria
- How to run it
- Example input/output
- Privacy/security notes
- Limitations
- Next improvements
- Plain-English explanation for business users

## First portfolio project ideas

- AI Workflow Readiness Analyzer
- AI Lead Qualification Tool
- AI Document Analyzer
- AI Output Evaluation Dashboard
- Support Ticket Triage Script
- Meeting Notes Action Item Extractor
- CRM Export Cleaner

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running scripts

Example:

```bash
python 01_python_basics/hello_business_python.py
```

## Current status

Initial learning scaffold created.
