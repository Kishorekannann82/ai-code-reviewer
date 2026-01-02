from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents.bug_agent import review_bugs
from agents.security_agent import review_security
from agents.performance_agent import review_performance
from agents.style_agent import review_style


# --------------------------------------------------
# SHARED STATE
# --------------------------------------------------
class ReviewState(TypedDict):
    code: str
    bug_report: str
    security_report: str
    performance_report: str
    style_report: str


# --------------------------------------------------
# NODE FUNCTIONS
# --------------------------------------------------
def bug_node(state: ReviewState):
    return {
        "bug_report": review_bugs(state["code"])
    }


def security_node(state: ReviewState):
    return {
        "security_report": review_security(state["code"])
    }


def performance_node(state: ReviewState):
    return {
        "performance_report": review_performance(state["code"])
    }


def style_node(state: ReviewState):
    return {
        "style_report": review_style(state["code"])
    }


# --------------------------------------------------
# LANGGRAPH WORKFLOW
# --------------------------------------------------
def build_workflow():
    graph = StateGraph(ReviewState)

    graph.add_node("bug", bug_node)
    graph.add_node("security", security_node)
    graph.add_node("performance", performance_node)
    graph.add_node("style", style_node)

    graph.set_entry_point("bug")

    graph.add_edge("bug", "security")
    graph.add_edge("security", "performance")
    graph.add_edge("performance", "style")
    graph.add_edge("style", END)

    return graph.compile()

