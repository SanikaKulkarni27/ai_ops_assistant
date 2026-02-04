# AI Operations Assistant – GenAI Intern Assignment (TrulyMadly)

## Overview
This project is an AI Operations Assistant that accepts a natural language task, plans the required steps using a Planner agent, executes real API calls using an Executor agent, and validates/formats the output using a Verifier agent powered by an LLM.

The system demonstrates:
- Multi-agent design (Planner, Executor, Verifier)
- LLM-based reasoning with structured outputs
- Integration with real third-party APIs
- End-to-end runnable local application

---

## Architecture

**Planner Agent**
- Converts user task into a structured JSON plan with tools and parameters.

**Executor Agent**
- Executes the plan by calling real APIs:
  - GitHub API (search repositories)
  - OpenWeather API (current weather)

**Verifier Agent**
- Validates results and returns a clean final structured JSON response.

Flow:
User Task → Planner → Executor (APIs) → Verifier → Final Output

---

## Tech Stack

- Python 3.10+
- FastAPI (API server)
- Groq LLM (Llama 3.1)
- GitHub REST API
- OpenWeather API

---

## Setup Instructions

### 1. Clone Repository
```bash
git clone <your-repo-url>
cd ai_ops_assistant
