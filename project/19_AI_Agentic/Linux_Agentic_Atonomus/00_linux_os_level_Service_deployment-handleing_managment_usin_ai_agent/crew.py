
import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI

# Load environment variables from .env file
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

# Initialize the LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

# Define the agents
researcher = Agent(
    role='Senior Research Analyst',
    goal='Discover and analyze market trends and competitor activities.',
    backstory=(
        "You are a Senior Research Analyst at a leading tech consultancy. "
        "Your expertise lies in identifying emerging trends and providing critical insights."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False
)

writer = Agent(
    role='Professional Content Writer',
    goal='Craft compelling and informative articles based on research data.',
    backstory=(
        "You are a renowned Content Writer, known for your ability to "
        "transform complex research findings into engaging, easy-to-understand content."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False
)

def create_crew(topic):
    # Define tasks for the agents
    research_task = Task(
        description=f"Conduct a comprehensive analysis on the topic: {topic}. "
                    "Identify key trends, statistics, and notable companies.",
        agent=researcher,
        expected_output="A detailed bullet-point summary of the research findings."
    )

    writing_task = Task(
        description=(
            f"Using the research summary from the Research Analyst, write a compelling "
            f"blog post about '{topic}'. The article should be well-structured, "
            f"easy to read, and highlight the key findings."
        ),
        agent=writer,
        expected_output="A full, engaging blog post in Markdown format."
    )
    
    # Instantiate your crew with a sequential process
    return Crew(
        agents=[researcher, writer],
        tasks=[research_task, writing_task],
        process=Process.sequential,
        verbose=2
    )

if __name__ == '__main__':
    topic = "The rise of edge computing"
    ai_crew = create_crew(topic)
    result = ai_crew.kickoff()
    print("######################################")
    print("## Here is the multi-agent task result:")
    print("######################################")
    print(result)
