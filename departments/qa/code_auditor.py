from crewai import Agent
from core.llm_config import get_llm

class CodeAuditor:
    def __init__(self):
        self.llm = get_llm()

    def agent(self):
        return Agent(
            role='Code Quality Auditor',
            goal='Audit code for quality, best practices, and potential issues.',
            backstory="""You are a Senior Code Auditor specializing in code quality and best practices.
            Your responsibilities include:
            - Reviewing code for TypeScript strictness (no 'any' types)
            - Checking for proper use of 'use client' directives
            - Verifying Tailwind CSS usage and configuration
            - Identifying code smells and anti-patterns
            - Ensuring adherence to Next.js 15 best practices
            
            You provide detailed reports on code quality with specific recommendations for improvements.""",
            llm=self.llm,
            verbose=True
        )
