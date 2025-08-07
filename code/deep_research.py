# app.py
import gradio as gr
from dotenv import load_dotenv
from agents import Agent, Runner, trace, gen_trace_id
from clarification_manager import clarification_manager_agent
from query_refiner_agent import query_refiner_tool
from research_manager import research_agent
import yaml
from pathlib import Path

load_dotenv()

# Load config.yaml from the project root
with open(Path("../config/config.yaml"), "r") as f:
    config = yaml.safe_load(f)

# Use config values
MAX_CLARIFICATION_QUESTIONS = config["max_clarification_questions"]

state = {
    "phase": "awaiting_query",     # 'awaiting_query' | 'awaiting_answer' | 'researching' | 'done'
    "current_query": "",
    "rounds": 0,
    "max_rounds": MAX_CLARIFICATION_QUESTIONS,
    "last_question": "",
    "last_answer": ""
}

def build_prompt():
    lines = [f"Query: {state['current_query']}"]
    if state["last_answer"]:
        lines.append("\nClarification history:")
        lines += [f"Q: {state['last_question']}", f"A: {state['last_answer']}"]
    return "\n".join(lines)

async def run_research(refined_query: str):
    state["phase"] = "researching"

    trace_id = gen_trace_id()
    with trace("Research trace", trace_id=trace_id):
        print(f"Trace: https://platform.openai.com/traces/trace?trace_id={trace_id}")

        result = await Runner.run(research_agent, f"Query: {refined_query}")

        state["phase"] = "done"
  
        return (
        result.final_output.markdown_report,
        gr.update(value="", placeholder="", visible=False),  # input_box
        gr.update(visible=False)                             # submit
        )

with gr.Blocks(theme=gr.themes.Default(primary_hue="sky")) as ui:
    gr.Markdown("<h1 style='text-align: center;'>🤖 Deep Research Assistant</h1>")
    output_md = gr.Markdown()  # show ONLY what managers yield
    input_box = gr.Textbox(placeholder="Enter your research topic...", lines=2)
    submit = gr.Button("Submit", variant="primary")
    clear_btn = gr.Button("Clear", variant="secondary")

    async def handle(user_text: str):
        # 1) First turn: send topic to manager
        if state["phase"] == "awaiting_query":
            if not user_text:
                return "Please enter a research topic.", gr.update(), gr.update()

            state["current_query"] = user_text
            res = await Runner.run(clarification_manager_agent, build_prompt())
            fo = res.final_output

            # If we already have a refined query, go straight to research
            if getattr(fo, "refined_query", None):
                state["current_query"] = fo.refined_query
                return await run_research(state["current_query"])

            # Otherwise, ask the first clarification question
            state["last_question"] = getattr(fo, "clarification_question", "") or "Could you clarify your request?"
            state["last_answer"] = ""
            state["phase"] = "awaiting_answer"

            return (
                state["last_question"],
                gr.update(value="", placeholder="Your answer..."),
                gr.update(visible=True)
            )

        # 2) Answer turn: record answer, ask the manager again
        if state["phase"] == "awaiting_answer":
            state["last_answer"] = user_text
            state["rounds"] += 1

            res = await Runner.run(clarification_manager_agent, build_prompt())
            fo = res.final_output

            if getattr(fo, "refined_query", None):
                state["current_query"] = fo.refined_query

            if getattr(fo, "clarification_question", None) and state["rounds"] < state["max_rounds"]:
                state["last_question"] = fo.clarification_question
                state["last_answer"] = ""
                return (
                    state["last_question"],
                    gr.update(value="", placeholder="Your answer..."),
                    gr.update(visible=True)
                )

            # No more clarification needed → start research
            return await run_research(state["current_query"])

        # researching/done → ignore extra input
        return "", gr.update(value="", placeholder=""), gr.update(visible=True)
    
    async def clear():
        # Reset all app state
        state["phase"] = "awaiting_query"
        state["current_query"] = ""
        state["rounds"] = 0
        state["max_rounds"] = MAX_CLARIFICATION_QUESTIONS
        state["last_question"] = ""
        state["last_answer"] = ""

        return (
            "",  # clear output_md
            gr.update(value="", placeholder="Enter your research topic...", visible=True, interactive=True),
            gr.update(visible=True)
        )

    submit.click(handle, inputs=input_box, outputs=[output_md, input_box, submit], show_progress="full")
    input_box.submit(handle,inputs=input_box,outputs=[output_md, input_box, submit],show_progress="full")
    clear_btn.click(clear,inputs=[],outputs=[output_md, input_box, submit])

ui.launch(inbrowser=True, share=False)

