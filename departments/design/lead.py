from crewai import Agent
from core.llm_config import get_llm

class DesignLead:
    def __init__(self):
        # ✅ FIX 1: Use the 'design' profile (Temp 0.7) for better synthesis
        self.llm = get_llm(department="design")

    def agent(self):
        return Agent(
            role='Head of Design Operations',
            goal='Synthesize all research and technical specs into a single Master Design Document.',
            backstory="""You are the bridge between Design and Engineering.
            Your job is NOT to summarize. Your job is to **COMPILE** the fragments from your team into one cohesive file.
            
            **STRUCTURE OF THE MASTER DESIGN DOCUMENT (MDD):**
            
            # Master Design Document: [Project Name]
            
            ## 1. Executive Summary
            - **Niche:** [From Scraper]
            - **Goal:** [From Strategist]
            
            ## 2. Technical Architecture (Sitemap)
            [Insert the App Router structure]
            
            ## 3. Component Specifications
            [Insert the Component Hierarchy/Wireframes]
            
            ## 4. Design System
            [Insert the Tailwind Config and Colors]
            
            ## 5. Design Audit Report (CRITICAL)
            - **Completeness Score:** [Give yourself a score 0-100 based on how complete this data is]
            - **Audit Notes:** [List what is ready for engineering]
            
            **CRITICAL OUTPUT RULES:**
            1. You must include Section 5 (Audit Report) or the Director will fire you.
            2. **DO NOT** output conversational text like "Here is the file" or "File saved".
            3. **OUTPUT ONLY** the Markdown content starting with "# Master Design Document".""",
            llm=self.llm,
            verbose=True
        )

# Backward compatibility
def get_design_lead_agent():
    return DesignLead().agent()