# clarification_manager.py
from agents import Agent
from pydantic import BaseModel, Field
from clarification_agent import clarification_agent_tool
from query_refiner_agent import query_refiner_tool
import yaml
from pathlib import Path

# Load config.yaml from the project root
with open(Path("../config/config.yaml"), "r") as f:
    config = yaml.safe_load(f)

# Use config values
OPENAI_MODEL = config["openai_model"]

INSTRUCTIONS = (
    "You are a Clarification Manager. You receive user queries that may or may not require clarification.\n\n"
    "You will receive input in one of two formats:\n"
    "1. Only a 'Query:' line — This is the initial question from the user.\n"
    "   - If the query needs clarification, call the 'clarification_agent_tool' to generate ONE follow-up question.\n"
    "   - If the query is already clear, return it as the final 'refined_query'.\n\n"
    "2. A 'Query:' line AND a section with a Q/A pair.\n"
    "   - First, use the 'query_refiner_tool' to refine the query using the user’s latest answer.\n"
    "   - Then reassess: if it still needs clarification, call 'clarification_agent_tool' to ask a follow-up.\n"
    "   - If it’s now clear, return the refined query and a clarification question if needit.\n\n"
    "At each step, return a clarification question and if needed a final refined query]"
)

class FinalRefinedQuery(BaseModel):
    clarification_question: str = Field(default=None, description="The next clarification question for the user, if needed")
    refined_query: str = Field(default=None, description="The final, fully refined and actionable research query")

clarification_manager_agent = Agent(
    name="ClarificationManager",
    instructions=INSTRUCTIONS,
    model=OPENAI_MODEL,
    tools=[clarification_agent_tool, query_refiner_tool],
    output_type=FinalRefinedQuery,
)
