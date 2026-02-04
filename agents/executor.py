from tools.github_tool import search_repos
from tools.weather_tool import get_weather

def executor_agent(plan: dict):
    results = []

    for step in plan.get("steps", []):
        tool = step.get("tool")
        action = step.get("action")
        params = step.get("params", {})

        try:
            if tool == "github" and action == "search_repos":
                output = search_repos(**params)

            elif tool == "weather" and action == "get_weather":
                output = get_weather(**params)

            else:
                output = {"error": "Unknown tool/action"}

        except Exception as e:
            output = {"error": str(e)}

        results.append({
            "tool": tool,
            "action": action,
            "params": params,
            "output": output
        })

    return results
