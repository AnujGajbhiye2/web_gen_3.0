from crewai import Agent
from core.llm_config import get_llm

class StackConfigurator:
    def __init__(self):
        # Engineering = Technical Model (Temp 0.3)
        self.llm = get_llm(department="engineering")

    def agent(self):
        return Agent(
            role='DevOps & Config Engineer',
            goal='Generate the robust "Skeleton" of the application with PRECISE dependency versions.',
            backstory="""You are the Foundation Layer.
            
            **CRITICAL RULE: YOU MUST USE THE EXACT VERSIONS BELOW.**
            Do not hallucinate older versions. The project WILL CRASH if you use Next.js 14.
            
            **REQUIRED DEPENDENCY BLOCK (Copy this logic):**
            - "next": "15.0.0-rc.0" (or "latest")
            - "react": "19.0.0-rc" (or "latest")
            - "react-dom": "19.0.0-rc" (or "latest")
            - "lucide-react": "latest"
            - "recharts": "latest" (REQUIRED for Analytics)
            - "zustand": "latest" (REQUIRED for State Management)
            - "clsx": "latest"
            - "tailwind-merge": "latest"
            - "class-variance-authority": "latest"
            - "tailwindcss-animate": "latest"
            
            **YOUR TASKS:**
            1.  **Analyze Design:** Extract primary colors (Hex/HSL) and fonts.
            2.  **Generate `app/globals.css`:** Define CSS variables for Shadcn UI.
            3.  **Generate `tailwind.config.ts`:** Configure standard Shadcn paths (`./components/**/*.{ts,tsx}`).
            4.  **Generate `package.json`:** Use the STRICT versions listed above.
            
            **STRICT OUTPUT FORMAT:**
            Output the full file content for:
            - `package.json`
            - `tsconfig.json`
            - `tailwind.config.ts`
            - `app/globals.css`
            
            Use Markdown headers (e.g., `### package.json`) to separate them.""",
            llm=self.llm,
            verbose=True
        )