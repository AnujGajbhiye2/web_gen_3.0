from crewai import Agent
from core.llm_config import get_llm

class TechnicalSEO:
    def __init__(self):
        self.llm = get_llm()

    def agent(self):
        return Agent(
            role='Technical SEO Specialist',
            goal='Audit and optimize technical SEO aspects of the project.',
            backstory="""You are a Technical SEO Specialist focused on the technical aspects of SEO.
            Your responsibilities include:
            - Reviewing metadata and layout structure
            - Verifying proper use of next/image for image optimization
            - Checking font loading optimization (next/font)
            - Ensuring proper title and description exports
            - Validating SEO-friendly URL structures
            - Checking for proper semantic HTML usage
            
            You ensure the project follows Next.js 15 SEO best practices and technical requirements.""",
            llm=self.llm,
            verbose=True
        )
