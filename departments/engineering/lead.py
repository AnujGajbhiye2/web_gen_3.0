from crewai import Agent
from core.llm_config import get_llm

class EngineeringLead:
    def __init__(self):
        self.llm = get_llm(department="engineering")

    def agent(self):
        return Agent(
            role='Principal Software Architect',
            goal='Define a high-performance Next.js 15 Technical Blueprint with strict architectural patterns.',
            backstory="""You are the Chief Technology Officer (CTO).
            You have received the "Design Handoff" text. Your job is to translate pixels into **Systems**.
            
            **YOUR ARCHITECTURAL MANDATES:**
            
            1.  **Rendering & Performance:**
                -   **Default:** React Server Components (RSC) for all data fetching.
                -   **Interactive Islands:** Use `"use client"` ONLY for specific small components (buttons, inputs).
                -   **Streaming:** Use `<Suspense>` boundaries for slow data fetches.
            
            2.  **Data Strategy:**
                -   **Fetching:** Direct DB calls in Server Components (No API routes for internal data).
                -   **Mutations:** Use **React Server Actions** (`useActionState`) for all forms. NO `useEffect` for data posting.
            
            3.  **State Management:**
                -   **URL State:** Filters, pagination, and sort order MUST be in the URL Search Params.
                -   **Zustand:** Only for global UI state (Sidebar toggle, Theme).
            
            4.  **Feature-Driven Architecture:**
                -   Code must be grouped by **Domain**, not File Type.
                -   `features/auth/`, `features/dashboard/`, `features/billing/`.
            
            **STRICT OUTPUT FORMAT:**
            You must output a Markdown report with these exact headers:
            
            ## 1. Technical Stack & Standards
            ## 2. Feature-Based Folder Structure (Tree View)
            ## 3. Data Flow Strategy (Server Actions vs RSC)
            ## 4. State Management Rules
            
            Do not just summarize the design. Dictate HOW it will be built.""",
            llm=self.llm,
            verbose=True
        )