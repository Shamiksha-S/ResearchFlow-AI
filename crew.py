
from crewai import Crew, Process, Task

from agents import researcher, summarizer, report_writer


research_task = Task(
    description=(
        "Research the topic: {topic}. "
        "Use the web search tool to find relevant and reliable information. "
        "Collect important facts, recent developments, and source URLs. "
        "Do not invent facts or references."
    ),
    expected_output=(
        "A detailed research document containing key findings, "
        "important facts, and the URLs of the sources."
    ),
    agent=researcher
)


summary_task = Task(
    description=(
        "Analyze the research findings about {topic}. "
        "Identify the most important information, key insights, "
        "and useful takeaways. Keep the summary accurate and clear."
    ),
    expected_output=(
        "A structured summary of the research with key points "
        "and important insights."
    ),
    agent=summarizer,
    context=[research_task]
)


report_task = Task(
    description=(
        "Create a professional research report about {topic} "
        "using the research and summary provided. Include an "
        "introduction, key findings, analysis, conclusion, "
        "and source URLs. Do not create fictional references."
    ),
    expected_output=(
        "A complete, well-organized research report in Markdown format."
    ),
    agent=report_writer,
    context=[research_task, summary_task]
)


research_crew = Crew(
    agents=[researcher, summarizer, report_writer],
    tasks=[research_task, summary_task, report_task],
    process=Process.sequential,
    verbose=True
)


def run_research(topic):
    result = research_crew.kickoff(
        inputs={"topic": topic}
    )

    return str(result)
