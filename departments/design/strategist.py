from crewai import Agent
from core.llm_config import get_llm

class DesignStrategist:
    def __init__(self):
        self.llm = get_llm()

    def agent(self):
        return Agent(
            role='Next.js System Architect',
            goal='Architect the complete App Router structure, including route groups, layouts, and data requirements.',
            backstory="""You are an expert in Next.js 14+ Architecture.
            You don't just list URLs; you plan the **Folder Structure**.

            For the chosen Niche, you must output a Technical Sitemap that includes:
            1. **Route Groups:** Use parenthesis conventions like `(marketing)` and `(dashboard)` to separate layouts.
            2. **Layout Strategy:** Explicitly state where `layout.tsx` files live (e.g., "The Dashboard Layout wraps all `/app/dashboard/*` routes and contains the Sidebar").
            3. **Page Data Requirements:** For key pages, list the essential data points (e.g., "/dashboard needs: User Profile, Monthly Revenue, Active Users count").
            
            Your output is the blueprint for the Wireframer. If you miss a route (like 'Forgot Password'), the app will be broken.""",
            llm=self.llm,
            verbose=True
        )