from agents import Agent
from pydantic import BaseModel, Field
import yaml
from pathlib import Path

# Load config.yaml from the project root
with open(Path("../config/config.yaml"), "r") as f:
    config = yaml.safe_load(f)

# Use config values
OPENAI_MODEL = config["openai_model"]

INSTRUCTIONS = (
    "You are a helpful research clarifier. Given a user's web search query, along with any previously answered "
    "clarification questions, generate the next most useful clarification question that would help refine the query. "
    "Only generate one clarification question per request. "
    "Also provide a short explanation of why this question is helpful for improving the research."
)

class ClarificationQuestion(BaseModel):
    reason: str = Field(
        description="Your reasoning for why this clarification question is important for the query"
    )
    question: str = Field(
        description="The question to use for clarification"
    )

clarification_agent = Agent(
    name="ClarificationAgent",
    instructions=INSTRUCTIONS,
    model=OPENAI_MODEL,
    output_type=ClarificationQuestion,
)

clarification_agent_tool = clarification_agent.as_tool(
    tool_name="clarification_agent_tool",
    tool_description="Given a search query (and optionally previous clarification answers), generate one helpful follow-up question."
)
