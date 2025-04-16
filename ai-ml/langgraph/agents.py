"""
LangGraph - Multi-Agent Orchestration
Study notes on agentic AI systems
"""

from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated
from operator import add

# Define state
class AgentState(TypedDict):
    messages: Annotated[list, add]
    next_agent: str
    task_complete: bool

# Define agents as nodes
def research_agent(state: AgentState) -> dict:
    """Research agent gathers information."""
    messages = state["messages"]
    # Simulate research
    result = f"Research complete: Found 5 relevant sources"
    return {
        "messages": [result],
        "next_agent": "analyzer"
    }

def analyzer_agent(state: AgentState) -> dict:
    """Analyzer agent processes information."""
    messages = state["messages"]
    result = f"Analysis complete: Key insights identified"
    return {
        "messages": [result],
        "next_agent": "writer"
    }

def writer_agent(state: AgentState) -> dict:
    """Writer agent creates final output."""
    messages = state["messages"]
    result = f"Report generated based on {len(messages)} inputs"
    return {
        "messages": [result],
        "task_complete": True
    }

# Router function
def route_next(state: AgentState) -> str:
    if state.get("task_complete"):
        return END
    return state.get("next_agent", "research")

# Build graph
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("research", research_agent)
workflow.add_node("analyzer", analyzer_agent)
workflow.add_node("writer", writer_agent)

# Add edges
workflow.set_entry_point("research")
workflow.add_conditional_edges(
    "research",
    route_next,
    {"analyzer": "analyzer", END: END}
)
workflow.add_conditional_edges(
    "analyzer",
    route_next,
    {"writer": "writer", END: END}
)
workflow.add_conditional_edges(
    "writer",
    route_next,
    {END: END}
)

# Compile
app = workflow.compile()

# Run
result = app.invoke({
    "messages": ["Research AI trends"],
    "next_agent": "research",
    "task_complete": False
})
print(result["messages"])

# Updated: 2025-04-15
