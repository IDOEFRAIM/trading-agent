from langgraph.graph import StateGraph, END
from src.state import AgentState
from src.agents import (
    data_scout_node,
    technical_analyst_node,
    fundamental_analyst_node,
    sentiment_analyst_node,
    risk_manager_node,
    head_trader_node
)

# Initialize the graph
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("data_scout", data_scout_node)
workflow.add_node("technical_analyst", technical_analyst_node)
workflow.add_node("fundamental_analyst", fundamental_analyst_node)
workflow.add_node("sentiment_analyst", sentiment_analyst_node)
workflow.add_node("risk_manager", risk_manager_node)
workflow.add_node("head_trader", head_trader_node)

# Define edges (Sequential flow for simplicity and deterministic message order)
workflow.set_entry_point("data_scout")
workflow.add_edge("data_scout", "technical_analyst")
workflow.add_edge("technical_analyst", "fundamental_analyst")
workflow.add_edge("fundamental_analyst", "sentiment_analyst")
workflow.add_edge("sentiment_analyst", "risk_manager")
workflow.add_edge("risk_manager", "head_trader")
workflow.add_edge("head_trader", END)

# Compile the graph
app = workflow.compile()
