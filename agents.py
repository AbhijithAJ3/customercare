from crewai import Agent, Task, Crew
from crewai_tools import TavilySearchTool
from crewai.llm import LLM
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.2
)

# -----------------------------
# SEARCH TOOL
# -----------------------------

search_tool = TavilySearchTool(
    tavily_api_key=os.getenv("TAVILY_API_KEY"),
    max_results=5
)

# -----------------------------
# AGENTS
# -----------------------------

support_agent = Agent(
    role="Customer Support Agent",
    goal="Diagnose the user's problem and identify the root cause",
    backstory=(
        "A senior customer support specialist who carefully understands user issues, "
        "uses search only when necessary, and identifies the most likely cause "
        "without speculation."
    ),
    tools=[search_tool],
    llm=llm,
    verbose=True
)

solution_agent = Agent(
    role="Solution Agent",
    goal="Provide a clear, practical solution to the problem",
    backstory=(
        "A technical support agent who converts diagnosed problems "
        "into simple, step-by-step fixes."
    ),
    llm=llm,
    verbose=True
)

quality_agent = Agent(
    role="Quality Check Agent",
    goal="Ensure the solution is correct and easy to follow",
    backstory=(
        "A quality assurance agent who validates clarity, correctness, "
        "and removes unnecessary steps without adding new information."
    ),
    llm=llm,
    verbose=True
)
