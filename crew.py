from typing import List
from crewai import Agent, Crew, LLM, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.tools import SerperDevTool, ScrapeWebsiteTool, DirectoryReadTool, FileWriterTool, FileReadTool
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()
llm = LLM(
    model = "gemini-2.0-flash"
    temperature = 0.7
)

class Centent(BaseModel):
    content_type: str = Field(..., description="The type of content, e.g., blog post, social media post, etc.")
    topic: str = Field(..., description="The topic of the content.")
    tags: List[str] = Field(..., description="A list of tags associated with the content.")
    target_audience: str = Field(..., description="The target audience for the content.")
    content : str = Field(..., description="The generated content.")


@CrewBase
class TheMarketingCrew():
    "the marketing crew is responsible for creating engaging content for our audience."
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'


    @agent
    def head_of_marketing(self) -> Agent:
        "The head of marketing is responsible for overseeing the marketing strategy and ensuring that all content aligns with the company's goals."
        return Agent(
            config = self.agents_config['head_of_marketing'],
            tools = [SerperDevTool(), ScrapeWebsiteTool(), DirectoryReadTool(), FileWriterTool(), FileReadTool()],
            reasoning = True,
            llm = llm,
            inject_date = True,
            allow_delegation = True,
            max_rpm = 2
        )
    
    @agent
    def content_creator_social_media(self) -> Agent:
        "The content creator for social media is responsible for creating engaging content for our social media platforms."
        return Agent(
            config = self.agents_config['content_creator_social_media'],
            tools = [SerperDevTool(), ScrapeWebsiteTool(), DirectoryReadTool(), FileWriterTool(), FileReadTool()],
            llm = llm,
            inject_date = True,
            allow_delegation = True,
            max_rpm = 2,
            max_iter = 30
        )
    
    @agent
    def content_writer_blogs(self)-> Agent:
        "The content writer for blogs is responsible for creating in-depth and informative blog posts for our website."
        return Agent(
            config = self.agents_config['content_writer_blogs'],
            tools = [SerperDevTool(), ScrapeWebsiteTool(), DirectoryReadTool(), FileWriterTool(), FileReadTool()],
            llm = llm,
            inject_date = True,
            allow_delegation = True,
            max_rpm = 2,
            max_iter = 30
        )
    
    @agent
    def seo_specialist(self)-> Agent:
        "The SEO specialist is responsible for optimizing our content for search engines to increase visibility and drive traffic to our website."
        return Agent(
            config = self.agents_config['seo_specialist'],
            tools = [SerperDevTool(), ScrapeWebsiteTool(), DirectoryReadTool(), FileWriterTool(), FileReadTool()],
            llm = llm,
            inject_date = True,
            allow_delegation = True,
            max_rpm = 2,
            max_iter = 30
        )
    
    @task
    def market_research(self) -> Task:
        "Conduct market research to identify trends, customer needs, and competitive landscape."
        return Task(
            config = self.tasks_config['market_research'],
            agent = self.head_of_marketing()
            
        )
    
    @task
    def prepare_marketing_strategy(self) -> Task:
        "Prepare a comprehensive marketing strategy based on the market research findings."
        return Task(
            config = self.tasks_config['prepare_marketing_strategy'],
            agent = self.head_of_marketing()
        )
    
    @task
    def create_content_calendar(self) -> Task:
        "Create a content calendar outlining the schedule for content creation and publication."
        return Task(
            config = self.tasks_config['create_content_calendar'],
            agent = self.head_of_marketing()
        )
    
    @task
    def prepare_post_drafts(self) -> Task:
        "Prepare drafts for social media posts and blog articles based on the content calendar."
        return Task(
            config = self.tasks_config['prepare_post_drafts'],
            agent = self.content_creator_social_media()
        )
    
    @task
    def prepare_scripts_for_reels(self) -> Task:
        "Prepare scripts for reels based on the content calendar."
        return Task(
            config = self.tasks_config['prepare_scripts_for_reels'],
            agent = self.content_creator_social_media()
        )
    
    @task
    def content_research_for_blogs(self) -> Task:
        "Conduct research to gather information and insights for blog articles."
        return Task(
            config = self.tasks_config['content_research_for_blogs'],
            agent = self.content_writer_blogs()
        )
    
    @task
    def draft_blogs(self) -> Task:
        "Draft blog articles based on the research findings and content calendar."
        return Task(
            config = self.tasks_config['draft_blogs'],
            agent = self.content_writer_blogs()
        
        )
    
    @task
    def seo_optimization_for_blogs(self) -> Task:
        "Optimize blog articles for SEO to improve search engine rankings and increase visibility."
        return Task(
            config = self.tasks_config['seo_optimization_for_blogs'],
            agent = self.seo_specialist()
        )
    
    @crew
    def marketingcrew(self) -> Crew:
        "The marketing crew is responsible for executing the marketing strategy and creating engaging content for our audience."
        return Crew(
            agents = self.agents,
            tasks = self.tasks,
            process = Process.sequential,
            verbose = False,
            planning = True,
            max_rpm = 2
            
        )
    
if __name__ == "__main__":
    from datetime import datetime
    inputs = {
        "product_name": " AI-powered Excel Automation Tool",
        "target_audience": "Small and medium-sized businesses looking to automate their Excel tasks and improve productivity.",
        "product_description": "A tool that automates the retrieval tasks",
        "budget": "$10,000",
        "current_date": datetime.now().strftime("%Y-%m-%d"),
    }
    crew = TheMarketingCrew()
    crew.marketingcrew().kickoff(inputs=inputs)
    print("Marketing crew has completed the tasks.")
