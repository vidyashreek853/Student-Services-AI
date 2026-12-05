
from typing import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command


class Refund(TypedDict):
    student: str
    amount: int
    approved: bool
    result: str


def prepare_refund(state: Refund):
    print(f"Preparing refund of ₹{state['amount']} for {state['student']}")
    return {"result": "waiting for human approval"}


def approval_gate(state: Refund):
    decision = interrupt({
        "message": "Approve this refund?",
        "student": state["student"],
        "amount": state["amount"]
    })

    return {"approved": decision}


def process_refund(state: Refund):
    if state["approved"] is True:
        print("MOCK REFUND API CALLED")
        return {"result": "Refund approved and simulated"}

    return {"result": "Refund rejected"}


builder = StateGraph(Refund)

builder.add_node("prepare", prepare_refund)
builder.add_node("approval", approval_gate)
builder.add_node("process", process_refund)

builder.add_edge(START, "prepare")
builder.add_edge("prepare", "approval")
builder.add_edge("approval", "process")
builder.add_edge("process", END)


graph = builder.compile(checkpointer=InMemorySaver())

config = {"configurable": {"thread_id": "student-001"}}

request = {
    "student": "Rahul",
    "amount": 2000,
    "approved": False,
    "result": ""
}

result = graph.invoke(request, config=config)

print("Paused:", result["__interrupt__"])

decision = input("Enter approve or reject: ").strip().lower()

result = graph.invoke(
    Command(resume=(decision == "approve")),
    config=config
)

print(result)
