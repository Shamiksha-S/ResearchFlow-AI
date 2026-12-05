
import gradio as gr
from crew import run_research


def generate_report(topic):
    if not topic.strip():
        return "Please enter a research topic."

    try:
        return run_research(topic)
    except Exception as error:
        return f"An error occurred: {error}"


with gr.Blocks(title="ResearchFlow AI") as demo:
    gr.Markdown("# ResearchFlow AI")
    gr.Markdown(
        "Your AI-powered multi-agent research assistant. "
        "Enter a topic to generate a detailed research report."
    )

    topic = gr.Textbox(
        label="Research Topic",
        placeholder="Enter a topic, e.g., Impact of AI on Healthcare",
        lines=2
    )

    generate_button = gr.Button("Generate Research Report")

    output = gr.Markdown(label="Research Report")

    generate_button.click(
        fn=generate_report,
        inputs=topic,
        outputs=output
    )


if __name__ == "__main__":
    demo.launch()

