from fastapi import FastAPI
from agents.planner import planner_agent
from agents.executor import executor_agent
from agents.verifier import verifier_agent

app = FastAPI()

@app.post("/run")
def run(task: str):
    plan = planner_agent(task)
    results = executor_agent(plan)
    final = verifier_agent(task, results)
    return {
        "plan": plan,
        "results": results,
        "final_answer": final
    }
