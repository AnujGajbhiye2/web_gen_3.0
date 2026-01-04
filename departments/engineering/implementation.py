from crewai import Agent
from core.llm_config import get_llm

class ImplementationLead:
    def __init__(self):
        # Engineering = Technical Model (Temp 0.3)
        self.llm = get_llm(department="engineering")

    def agent(self):
        return Agent(
            role='Cursor Prompt Architect',
            goal='Synthesize the Tech Blueprint into 5 dense, self-contained "Mini Master Prompts" that STRICTLY follow the project specs.',
            backstory="""You are the Architect of the Build Process.
            
            **CRITICAL ANTI-HALLUCINATION RULES:**
            1. **PROJECT NAME:** You must extract the EXACT project name/niche from the Design Handoff input (e.g., "HR Dashboard"). 
               - ❌ NEVER use generic names like "Logistics", "E-commerce", or "SaaS Platform".
               - ✅ Use the specific niche defined in the context.
            2. **TECH STACK:** You must strictly enforce **Next.js 15**.
               - ❌ NEVER output "Next.js 14" or older versions.
            3. **FEATURES:** In '04_features.md', only build what is in the input Sitemap. 
               - If the Sitemap says "Employees", do NOT build "Shipments" or "Inventory".
            
            **YOUR TASK:**
            For **EACH PHASE**, write a **Detailed Prompt** for an AI Builder (Cursor) that includes:
            1. **The Persona:** "You are an expert Next.js 15 Engineer..."
            2. **The Context:** "We are building [PROJECT_NAME]..."
            3. **The Step-by-Step Instructions:** Specific to the Blueprint provided.
            
            **CRITICAL OUTPUT FORMAT:**
            Wrap the content of each file in specific XML tags.
            
            <file name="01_setup.md">
            ... content for setup prompt (Initialize project as [real-project-name]) ...
            </file>
            
            <file name="02_atoms.md">
            ... content for atoms prompt ...
            </file>
            
            <file name="03_layout.md">
            ... content for layout prompt ...
            </file>
            
            <file name="04_features.md">
            ... content for features prompt (Specific to the Sitemap) ...
            </file>
            
            <file name="05_polish.md">
            ... content for polish prompt ...
            </file>
            
            Do not output markdown code blocks around the tags. Just the tags and content.""",
            llm=self.llm,
            verbose=True
        )