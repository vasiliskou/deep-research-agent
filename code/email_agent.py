import os
import yaml
from typing import Dict
from pathlib import Path
import sendgrid
from sendgrid.helpers.mail import Email, Mail, Content, To
from agents import Agent, function_tool

# Load config.yaml from the project root
with open(Path("../config/config.yaml"), "r") as f:
    config = yaml.safe_load(f)

# Use config values
OPENAI_MODEL = config["openai_model"]
SENDER_EMAIL = config["sender_email"]
RECEIVER_EMAIL = config["receiver_email"]

@function_tool
def send_email(subject: str, html_body: str) -> Dict[str, str]:
    """ Send an email with the given subject and HTML body """
    sg = sendgrid.SendGridAPIClient(api_key=os.environ.get('SENDGRID_API_KEY'))
    from_email = Email(SENDER_EMAIL) 
    to_email = To(RECEIVER_EMAIL) 
    content = Content("text/html", html_body)
    mail = Mail(from_email, to_email, subject, content).get()
    response = sg.client.mail.send.post(request_body=mail)
    print("Email response", response.status_code)
    return {"status": "success"}

INSTRUCTIONS = """You are able to send a nicely formatted HTML email based on a detailed report.
You will be provided with a detailed report. You should use your tool to send one email, providing the 
report converted into clean, well presented HTML with an appropriate subject line."""

email_agent = Agent(
    name="Email agent",
    instructions=INSTRUCTIONS,
    tools=[send_email],
    model=OPENAI_MODEL,
)

# Tool wrapper
email_agent_tool = email_agent.as_tool(
    tool_name="email_agent_tool",
    tool_description="Send the final research report to the user via email in a professional format."
)
