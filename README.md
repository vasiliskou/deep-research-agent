# 🤖 Deep Research Agent

A multi-agent research assistant powered by the **OpenAI Agents SDK**. It guides users through refining their research questions, plans targeted real-time web searches, and synthesizes the results into a well-structured markdown report. The final output is not only displayed via a clean Gradio interface but is also sent directly to the user’s email. Ideal for deep dives into any topic — from academic inquiries to market research — this assistant automates the full research pipeline.

---

## 🧠 Features

- Multi-turn clarification of research queries  
- Automatic search planning  
- Real web search execution using `WebSearchTool` from OpenAI  
- Detailed report generation in Markdown format  
- Email delivery of the final report  
- Gradio Blocks interface for user interaction  
- Centralized configuration via `config.yaml`  


---

## 🖼️ Gradio Interface Preview

![Gradio UI Screenshot](assets/clarification.png)

---

## 🧩 Agents Overview

The project is built around a modular, agent-based architecture using OpenAI’s Agents SDK. Each agent is responsible for a distinct task in the research workflow:

- **`clarification_agent.py`**: Suggests clarification questions to better understand the user's initial query.  
- **`query_refiner_agent.py`**: Refines the user query based on previous clarification questions and answers.  
- **`clarification_manager.py`**: Manages multi-turn conversations to iteratively improve the user's query before research begins.  
- **`planner_agent.py`**: Generates a list of web searches needed to answer the refined query.  
- **`search_agent.py`**: Executes real-time web searches for each planned search term and returns concise summaries.  
- **`writer_agent.py`**: Synthesizes all collected search results into a structured, markdown-formatted research report.  
- **`email_agent.py`**: Sends the final report to a recipient via email using SendGrid integration.  
- **`research_manager.py`**: Orchestrates the complete workflow — planning, searching, writing, and emailing — by chaining the above tools.  
---
## ⚙️ Configuration

Edit `config/config.yaml` to customize the application's behavior.

Also, create a `.env` file in the root directory with the following environment variables:

- `OPENAI_API_KEY` – your OpenAI API key  
- `SENDGRID_API_KEY` – your SendGrid API key (for email delivery)  

---

## 🚀 Running Locally

```bash
uv sync
cd code
uv run deep_research.py
```

---

## 🖼️ Gradio: Final Markdown report

![Gradio UI Screenshot](assets/result.png)