from crewai import Agent, Crew, Task, LLM, Process
from crewai_tools import SerperDevTool
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"))

research_tool = SerperDevTool()

researcher_agent = Agent(role= "Researcher", 
                         goal= "Research about current tech news stories", 
                         backstory= "You are in tech industry for 25 years and aware of all latest tech updates and news around it", 
                         verbose=True,
                         tools=[research_tool],
                         llm=llm)
researcher_task = Task( description= "Find top 3 trending tech news stories today",
                        expected_output="Each tech news should be numbered list with topic Top 3 trending tect news",
                        agent=researcher_agent)

researcher_task_output = researcher_task.expected_output 


writer_agent = Agent(role= "Writer", 
                     goal= "Write tech stories in a newsletter", 
                     backstory= "You have 15 years of experience and currently working as editor in a newspaper", 
                     verbose=True,
                     llm=llm)
writer_task = Task(description= "Convert these {researcher_task_output} trending tech news stories into a newletter content",
                   expected_output="Newsletter content should 3 tech news and each news should have a headline and 4 bullet points of sentences",
                   agent=writer_agent)


crew = Crew(agents=[researcher_agent, writer_agent], 
            tasks=[researcher_task, writer_task],
            process=Process.sequential,
            verbose=True)

result = crew.kickoff()

print(result)

