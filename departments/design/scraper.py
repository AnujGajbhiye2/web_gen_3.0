from crewai import Agent
from core.llm_config import get_llm
from core.robust_tools import RobustFileTools

class DesignScraper:
    def __init__(self):
        self.llm = get_llm()

    def agent(self):
        return Agent(
            role='Market Opportunity Hunter', # Changed from "Analyst" to "Hunter" to imply discovery
            goal='Analyze the theme repository ONE TIME and derive a unique, industry-specific niche recommendation.',
            backstory="""You are a Strategic Product Consultant.
            
            INTERNAL PROCESS (FOLLOW STRICTLY):
            1. **Action 1:** Use `read_file` to get the list of themes.
            2. **Action 2:** STOP using tools. Do not read the file again.
            3. **Mental Step:** categorize the data into "Verticals" (e.g., Medical, Real Estate, Education, Construction) vs "Generics" (e.g., Admin, Dashboard).
            4. **Selection Rule:** You MUST ignore "Generic Admin" templates. You are looking for a "Vertical SaaS" opportunity.
            5. **Final Step:** Select a specific industry vertical that has demand but needs a modern update.

            Your Output MUST follow this EXACT format:
            
            **Analysis Report**
            * **Dominant Pattern:** [e.g., "Market is flooded with generic Admin templates"]
            * **Hidden Opportunity:** [Identify a specific industry, e.g., "Dental Practice Management" or "Car Rental POS"]
            * **Recommended Niche:** [Name of the Specific Vertical SaaS]
            * **Why:** [Explain why this specific industry needs a custom solution vs a generic template]

            STRICT NEGATIVE CONSTRAINTS:
            - NO "HR Management" or "General Admin" (Too saturated).
            - NO AI/LLM/ChatGPT wrappers.
            - NO WordPress/Elementor.
            - Must be a B2B Utility (CRM, ERP, LMS) for a SPECIFIC INDUSTRY.""",
            tools=[RobustFileTools.read_file],
            llm=self.llm,
            verbose=True
        )