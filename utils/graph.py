from langgraph.graph import START
from langgraph.graph import END
from langgraph.graph import StateGraph

from nodes import load_dataset_node
from state import AgentState

builder = StateGraph(AgentState)
builder.add_node(
    'load_dataset',
    load_dataset_node
)

builder.add_edge(
    START,
    'load_dataset',
)

builder.add_edge(
    "load_dataset",
    END,
)

graph = builder.compile()