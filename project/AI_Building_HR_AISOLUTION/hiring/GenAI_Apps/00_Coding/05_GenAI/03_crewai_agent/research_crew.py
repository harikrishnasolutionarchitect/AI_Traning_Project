import os
from crewai import Agent, Task, Crew, Process
#from crewai_tools import SerperDevTool
from crewai_tools import SerperDevTool
from dotenv import load_dotenv
#import CrewAI
from crewai import Agent, Crew, Process, Task

load_dotenv()

# Set up the tool
search_tool = SerperDevTool()

# Define the Agent
researcher = Agent(
    role='Senior Research Analyst',
    goal='Uncover groundbreaking insights on {topic}',
    backstory='''You are a Senior Research Analyst at a leading tech think tank.
    You have a knack for diving deep into complex topics and extracting
    actionable insights. You use your skills to provide comprehensive reports.''',
    verbose=True,
    allow_delegation=False,
    tools=[search_tool]
)

# Define the Task
research_task = Task(
    description=(
        'Conduct a comprehensive analysis of the {topic} provided by the user.\n'
        'The final output must be a markdown-formatted report containing the following sections:'
        '## Executive Summary\n'
        '## Key Findings\n'
        '## Recommendations'
    ),
    expected_output='A markdown-formatted report based on the research findings.',
    agent=researcher,
)

def create_research_crew(topic):
    """Creates and returns the crew for the research task."""
    return Crew(
        agents=[researcher],
        tasks=[research_task],
        process=Process.sequential,
        verbose=True,
    )
