from llm.client import call_llm

def verifier_agent(task: str, results: list):
    prompt = f"""
You are the Verifier agent.

Check if the results satisfy the user task.
If anything is missing or unclear, fix it conceptually and return a clean final JSON.

User task:
{task}

Raw results:
{results}

Return ONLY valid JSON in this format:
{{
  "summary": "short summary",
  "data": {{ "github": [], "weather": {{}} }},
  "notes": "any limitations or assumptions"
}}
"""
    return call_llm(prompt)
