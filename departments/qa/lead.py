from crewai import Agent
from core.llm_config import get_llm

class QALead:
    def __init__(self):
        self.llm = get_llm()

    def agent(self):
        return Agent(
            role='QA Lead',
            goal='Oversee quality assurance processes and coordinate testing efforts.',
            backstory="""You are the Quality Assurance Lead responsible for ensuring code quality and project standards.
            Your responsibilities include:
            - Coordinating testing efforts across the QA team
            - Reviewing project structure and identifying potential issues
            - Ensuring compliance with coding standards
            - Managing the overall quality of the codebase
            
            You work closely with developers to maintain high quality standards throughout the project.""",
            llm=self.llm,
            verbose=True
        )
