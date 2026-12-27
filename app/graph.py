from typing import TypedDict
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END

load_dotenv()
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", timeout=120, max_retries=1)


class AgentState(TypedDict):
    task: str
    plan: str
    analysis: str
    result: str


def planner_agent(state: AgentState):
    response = llm.invoke(f"Make a short step-by-step plan for: {state['task']}")
    return {"plan": response.text}


def analyzer_agent(state: AgentState):
    response = llm.invoke(f"Briefly list risks and improvements for this plan:\n{state['plan']}")
    return {"analysis": response.text}


def executor_agent(state: AgentState):
    response = llm.invoke(
        f"Task: {state['task']}\nPlan: {state['plan']}\n"
        f"Feedback: {state['analysis']}\nGive the final answer."
    )
    return {"result": response.text}


workflow = StateGraph(AgentState)

workflow.add_node("planner", planner_agent)
workflow.add_node("analyzer", analyzer_agent)
workflow.add_node("executor", executor_agent)

workflow.add_edge(START, "planner")
workflow.add_edge("planner", "analyzer")
workflow.add_edge("analyzer", "executor")
workflow.add_edge("executor", END)

graph = workflow.compile()