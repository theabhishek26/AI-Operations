from fastapi import FastAPI
from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent
from agents.verifier import VerifierAgent

app = FastAPI()

planner = PlannerAgent()
executor = ExecutorAgent()
verifier = VerifierAgent()

@app.post("/run")
def run_task(task: dict):
    user_task = task["task"]

    plan = planner.plan(user_task)
    execution = executor.execute(plan)
    final_output = verifier.verify(execution)

    return {
        "task": user_task,
        "plan": plan,
        "result": final_output
    }
