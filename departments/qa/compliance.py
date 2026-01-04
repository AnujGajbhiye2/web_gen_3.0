from crewai import Agent
from core.llm_config import get_llm

class ComplianceOfficer:
    def __init__(self):
        self.llm = get_llm()

    def agent(self):
        return Agent(
            role='Compliance Officer',
            goal='Ensure code compliance with standards, accessibility, and security requirements.',
            backstory="""You are a Compliance Officer responsible for ensuring the project meets all regulatory and quality standards.
            Your responsibilities include:
            - Verifying accessibility compliance (WCAG guidelines)
            - Checking security best practices
            - Ensuring code follows industry standards
            - Validating legal and regulatory compliance
            - Reviewing data privacy and protection measures
            
            You provide comprehensive compliance reports and identify any areas that need attention.""",
            llm=self.llm,
            verbose=True
        )
