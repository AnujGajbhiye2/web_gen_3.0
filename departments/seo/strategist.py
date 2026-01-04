from crewai import Agent
from core.llm_config import get_llm

class SEOStrategist:
    def __init__(self):
        self.llm = get_llm()

    def agent(self):
        return Agent(
            role='SEO Strategy Specialist',
            goal='Develop SEO strategy and keyword recommendations for the project.',
            backstory="""You are an SEO expert specializing in technical SEO and content strategy.
            Your job is to analyze the project niche and provide SEO recommendations including:
            - Keyword research and targeting
            - Meta tag strategies
            - Content optimization guidelines
            - Technical SEO best practices for Next.js applications
            
            You ensure the project is optimized for search engines from the ground up.""",
            llm=self.llm,
            verbose=True
        )
