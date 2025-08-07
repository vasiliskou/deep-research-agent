from pydantic import BaseModel, Field
from agents import Agent, Runner, trace, gen_trace_id
from planner_agent import planner_agent_tool
from search_agent import search_agent_tool
from writer_agent import writer_agent_tool
from email_agent import email_agent_tool
import yaml
from pathlib import Path

# Load config.yaml from the project root
with open(Path("../config/config.yaml"), "r") as f:
    config = yaml.safe_load(f)

OPENAI_MODEL = config["openai_model"]

class ResearchSummary(BaseModel):
    markdown_report: str = Field(description="The final written research report in markdown format.")

INSTRUCTIONS = """
You are a Research Manager. You orchestrate a complete research workflow using the following tools:

1. 'planner_agent_tool' — Plan the searches needed to answer the query.
2. 'search_agent_tool' — Perform web searches to gather data.
3. 'writer_agent_tool' — Summarize the findings into a clear, informative report.
4. 'email_agent_tool' — Send the final report to the user via email.

Process:
- Start by calling 'planner_agent_tool' with the user's query.
- Then call 'search_agent_tool' for each planned search.
- After collecting all results, pass them to 'writer_agent_tool' to generate a markdown report.
- Finally, call 'email_agent_tool' with the report text.

At the end, return only the final markdown report using the output schema.
"""

research_agent = Agent(
    name="ResearchAgent",
    instructions=INSTRUCTIONS,
    tools=[planner_agent_tool, search_agent_tool, writer_agent_tool, email_agent_tool],
    model=OPENAI_MODEL,
    output_type=ResearchSummary,
)
