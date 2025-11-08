import os
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from tools import windows_command_tool, software_installer_tool
from dotenv import load_dotenv

load_dotenv()
os.environ["OPENAI_MODEL_NAME"] = "gpt-4o" # or your preferred model

# Define the LLM
llm = ChatOpenAI(temperature=0.7)

# Define the agents
installer_agent = Agent(
    role='Software Deployment Agent',
    goal='Deploy specified software on a Windows system using the Software Installer tool.',
    backstory='An expert in Windows system administration and software deployment.',
    tools=[software_installer_tool],
    verbose=True,
    llm=llm,
)

troubleshooter_agent = Agent(
    role='Windows Troubleshooter',
    goal='Diagnose and provide solutions for Windows system issues using the Windows Command Tool.',
    backstory='A specialist in network configuration and system diagnostics for Windows.',
    tools=[windows_command_tool],
    verbose=True,
    llm=llm,
)

# Define the tasks
def create_deployment_task(request: str) -> Task:
    return Task(
        description=f"Analyze the following request and deploy the necessary software on a Windows system: {request}",
        agent=installer_agent,
        expected_output="A confirmation message that the software was successfully installed or a detailed failure report.",
    )

def create_troubleshooting_task(request: str) -> Task:
    return Task(
        description=f"Analyze the following Windows system issue and provide a diagnostic report or solution using system commands: {request}",
        agent=troubleshooter_agent,
        expected_output="A diagnostic summary and potential solution steps.",
    )

def create_crew(tasks: list) -> Crew:
    return Crew(
        agents=[installer_agent, troubleshooter_agent],
        tasks=tasks,
        verbose=2,
        process=Process.sequential,
    )
