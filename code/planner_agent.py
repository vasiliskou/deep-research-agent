from pydantic import BaseModel, Field
from agents import Agent
import yaml
from pathlib import Path

# Load config.yaml from the project root
with open(Path("../config/config.yaml"), "r") as f:
    config = yaml.safe_load(f)

# Use config values
OPENAI_MODEL = config["openai_model"]
HOW_MANY_SEARCHES = config["maximum_searches"]

INSTRUCTIONS = f"You are a helpful research assistant. Given a query, come up with a set of web searches \
to perform to best answer the query. Output {HOW_MANY_SEARCHES} terms to query for."

class WebSearchItem(BaseModel):
    reason: str = Field(description="Your reasoning for why this search is important to the query.")
    query: str = Field(description="The search term to use for the web search.")

class WebSearchPlan(BaseModel):
    searches: list[WebSearchItem] = Field(description="A list of web searches to perform to best answer the query.")
    
planner_agent = Agent(
    name="PlannerAgent",
    instructions=INSTRUCTIONS,
    model=OPENAI_MODEL,
    output_type=WebSearchPlan,
)

# Tool wrapper
planner_agent_tool = planner_agent.as_tool(
    tool_name="planner_agent_tool",
    tool_description="Given a research query, generate a list of specific web search terms with reasoning for each. Use this tool to plan which searches will help answer the original question effectively."
)