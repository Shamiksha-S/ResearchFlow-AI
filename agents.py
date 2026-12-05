
import os
from dotenv import load_dotenv
from crewai import Agent, LLM
from search_tool import search_web

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError(
        "GOOGLE_API_KEY is missing. Please check your .env file."
    )

llm = LLM(
  model="gemini/gemini-3.5-flash-lite",
    api_key=api_key,
    temperature=0.3
)

researcher = Agent(
    role="Senior Web Researcher",
    goal=(
        "Find accurate, relevant and recent information "
        "about {topic} using web searches."
    ),
    backstory=(
        "You are an experienced research analyst who searches "
        "the web, evaluates sources and collects useful information."
    ),
    llm=llm,
    tools=[search_web],
    verbose=True,
    allow_delegation=False
)

summarizer = Agent(
    role="Research Summarizer",
    goal=(
        "Analyze research findings about {topic} and create "
        "a clear, informative summary."
    ),
    backstory=(
        "You are an expert at analyzing information, identifying "
        "key insights and removing irrelevant details."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False
)

report_writer = Agent(
    role="Research Report Writer",
    goal=(
        "Create a professional, structured research report "
        "about {topic} using the collected findings."
    ),
    backstory=(
        "You are a professional report writer who creates "
        "well-organized reports with introductions, findings, "
        "conclusions and references."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False
)
