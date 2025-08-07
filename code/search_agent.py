from agents import Agent, WebSearchTool, ModelSettings
import yaml
from pathlib import Path

# Load config.yaml from the project root
with open(Path("../config/config.yaml"), "r") as f:
    config = yaml.safe_load(f)

# Use config values
OPENAI_MODEL = config["openai_model"]

INSTRUCTIONS = (
    "You are a research assistant. Given a search term, you search the web for that term and "
    "produce a concise summary of the results. The summary must 2-3 paragraphs and less than 300 "
    "words. Capture the main points. Write succintly, no need to have complete sentences or good "
    "grammar. This will be consumed by someone synthesizing a report, so its vital you capture the "
    "essence and ignore any fluff. Do not include any additional commentary other than the summary itself."
)

search_agent = Agent(
    name="Search agent",
    instructions=INSTRUCTIONS,
    tools=[WebSearchTool(search_context_size="low")],
    model=OPENAI_MODEL,
    model_settings=ModelSettings(tool_choice="required"),
)

# Tool wrapper
search_agent_tool = search_agent.as_tool(
    tool_name="search_agent_tool",
    tool_description="Search the web using a given term and return a brief, factual summary of the results (under 300 words)."
)