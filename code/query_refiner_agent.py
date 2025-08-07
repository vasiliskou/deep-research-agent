from agents import Agent
from pydantic import BaseModel, Field
import yaml
from pathlib import Path

# Load config.yaml from the project root
with open(Path("../config/config.yaml"), "r") as f:
    config = yaml.safe_load(f)

# Use config values
OPENAI_MODEL = config["openai_model"]

# Instructions given to the agent
INSTRUCTIONS = (
    "You are a research assistant. Your job is to take an initial research query, a clarification question, "
    "and the user's answer, and produce an improved version of the original query. "
    "Rewrite the query to naturally incorporate the clarified information. "
    "Respond with only the refined query and nothing else."
)

# Output schema (still structured)
class RefinedQuery(BaseModel):
    refined_query: str = Field(
        description="A rewritten version of the original query that includes the clarification"
    )

# Agent with prompt-style input (no input_type)
query_refiner_agent = Agent(
    name="QueryRefinerAgent",
    instructions=INSTRUCTIONS,
    model=OPENAI_MODEL,
    output_type=RefinedQuery,
)

# Tool wrapper
query_refiner_tool = query_refiner_agent.as_tool(
    tool_name="query_refiner_tool",
    tool_description="Takes a research query and a clarification (Q&A) and returns an improved version of the query."
)
