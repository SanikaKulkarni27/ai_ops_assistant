import json
from llm.client import call_llm

def planner_agent(user_task: str):
    prompt = f"""
You are the Planner agent.

Convert the user task into a JSON plan with steps and tools.
Use only these tools:
- github.search_repos(language, limit)
- weather.get_weather(city)

User task:
{user_task}

Return ONLY valid JSON in this exact format:
{{
  "steps": [
    {{"tool": "github", "action": "search_repos", "params": {{"language": "python", "limit": 3}}}},
    {{"tool": "weather", "action": "get_weather", "params": {{"city": "Mumbai"}}}}
  ]
}}
"""
    response = call_llm(prompt)
    return json.loads(response)
