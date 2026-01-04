from crewai import Agent, Task, Crew, Process
from core.llm_config import get_llm
from core.scraper_tools import ThemeForestTools
import os

class ThemeCollector:
    def __init__(self):
        self.llm = get_llm(department="research")

    def collector_agent(self):
        return Agent(
            role='Theme Repository Curator',
            goal='Scrape and compile a list of the latest trending web templates.',
            backstory="""You are a data collector. Your only job is to fetch raw data 
            from marketplaces and save it for the design team. You do not analyze, you collect.""",
            tools=[ThemeForestTools.scrape_theme_names, ThemeForestTools.save_themes_to_file],
            llm=self.llm,
            verbose=True
        )

    def run_collection(self, search_term="nextjs"):
        """
        Runs the scraping mission and saves to data/repository.txt
        """
        agent = self.collector_agent()
        
        # We can scrape multiple pages if needed, for now let's do Page 1 & 2
        urls = [
            f"https://themeforest.net/search/{search_term}?sort=sales",
            f"https://themeforest.net/search/{search_term}?page=2&sort=sales"
        ]
        
        task_scrape = Task(
            description=f"""
            1. Visit these URLs: {urls}
            2. Extract all theme titles using the 'Scrape Theme Names' tool for each URL.
            3. Combine all theme titles from both URLs into a single list.
            4. Remove any duplicates to create a clean list of unique theme names.
            5. Use the 'Save Themes to File' tool to save the complete list of unique theme names to 'data/theme_repository.txt'.
            6. Each theme name should be on its own line in the file.
            """,
            expected_output="A confirmation message indicating how many unique themes were saved to data/theme_repository.txt.",
            agent=agent
        )

        crew = Crew(
            agents=[agent],
            tasks=[task_scrape],
            process=Process.sequential,
            verbose=True
        )

        return crew.kickoff()