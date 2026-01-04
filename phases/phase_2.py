# Audit & Repair Logic

import os
from crewai import Crew, Task, Process
from core.logger import logger

# --- IMPORTS: TOOLS ---
# These tools allow agents to "see" the files you built with Cursor
from core.robust_tools import RobustFileTools

# --- IMPORTS: EXECUTIVE ---
from departments.executive.director import ExecutiveDept

# --- IMPORTS: QA DEPARTMENT ---
from departments.qa.lead import QALead
from departments.qa.code_auditor import CodeAuditor
from departments.qa.compliance import ComplianceOfficer
from departments.qa.tech_seo import TechnicalSEO

def run_phase_2(project_root_path=None):
    logger.info("\n🧐 STARTING PHASE 2: CODE AUDIT & QUALITY ASSURANCE")
    logger.info("======================================================")

    # 1. Path Validation
    if not project_root_path:
        # Default to the folder name suggested in Phase 1
        project_root_path = os.path.join(os.getcwd(), "hr-management-dashboard")
    
    if not os.path.exists(project_root_path):
        logger.error(f"❌ ERROR: Project path not found: {project_root_path}")
        logger.info("Did you forget to build the app with Cursor?")
        return

    logger.info(f"📂 Auditing Target: {project_root_path}")

    # 2. Instantiate Agents
    executive = ExecutiveDept()
    director = executive.director_agent()
    qa_lead = QALead().agent()
    auditor = CodeAuditor().agent()
    compliance = ComplianceOfficer().agent()
    seo = TechnicalSEO().agent()

    # 3. Define Tasks
    
    # Task 1: Reconnaissance (The QA Lead maps the territory)
    t1_recon = Task(
        description=f"""
        Scan the project directory at '{project_root_path}'.
        1. List all files to understand the project structure.
        2. Identify key configuration files (package.json, next.config.mjs, tailwind.config.ts).
        3. Identify the main page files (app/page.tsx, app/layout.tsx).
        
        Output a "Project Structure Report" listing what exists and what is missing based on standard Next.js 15 patterns.
        """,
        expected_output="Directory listing and structure analysis.",
        agent=qa_lead,
        tools=[RobustFileTools.list_files] # Give the Lead "Binoculars"
    )

    # Task 2: Code Quality Audit (The Auditor reads the code)
    t2_audit = Task(
        description=f"""
        Read the critical source files in '{project_root_path}'.
        Specifically check:
        1. `app/layout.tsx` (Check for Metadata and Font setup).
        2. `app/(dashboard)/page.tsx` (Check for Server Components/Async).
        3. `components/ui/button.tsx` (Check for 'use client' and Props).
        
        Look for:
        - "Any" types in TypeScript (Strictness check).
        - Hardcoded colors instead of Tailwind variables.
        - Missing 'use client' on interactive components.
        """,
        expected_output="Code Quality Report with Pass/Fail grades.",
        agent=auditor,
        context=[t1_recon],
        tools=[RobustFileTools.read_file] # Give the Auditor "Reading Glasses"
    )

    # Task 3: SEO & Performance Check
    t3_seo = Task(
        description="""
        Review the Metadata and Layout structure.
        1. Are `title` and `description` exported in `layout.tsx`?
        2. Are images using `next/image`?
        3. Is the font loading optimized (next/font)?
        """,
        expected_output="SEO & Performance Audit.",
        agent=seo,
        context=[t1_recon],
        tools=[RobustFileTools.read_file]
    )

    # Task 4: The Final Verdict (Director)
    t4_signoff = Task(
        description="""
        Review the Audit Reports from QA, Auditor, and SEO.
        
        DECISION LOGIC:
        - If any Critical Issues (Crashes, Type Errors) -> "NO-GO".
        - If Score > 90 -> "GO".
        
        OUTPUT:
        If "NO-GO": Generate a 'repair_instructions.md' file with specific fix commands for Cursor.
        If "GO": Generate a 'release_notes.md' summarizing the build quality.
        """,
        expected_output="Final Decision + Markdown File (Repair Instructions or Release Notes).",
        agent=director,
        context=[t1_recon, t2_audit, t3_seo],
        output_file="data/audit_result.md"
    )

    # 4. Run Crew
    audit_crew = Crew(
        agents=[qa_lead, auditor, compliance, seo, director],
        tasks=[t1_recon, t2_audit, t3_seo, t4_signoff],
        verbose=True,
        process=Process.sequential
    )

    try:
        result = audit_crew.kickoff()
        
        # Check for NO-GO decision in the result and output file
        result_str = str(result).upper()
        no_go_detected = "NO-GO" in result_str
        
        # Also check the output file if it exists
        audit_result_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "audit_result.md")
        if os.path.exists(audit_result_path):
            try:
                with open(audit_result_path, "r", encoding="utf-8") as f:
                    file_content = f.read().upper()
                    if "NO-GO" in file_content:
                        no_go_detected = True
            except Exception as e:
                logger.warning(f"Could not read audit_result.md: {e}")
        
        if no_go_detected:
            logger.error("\n❌ AUDIT FAILED: Director issued NO-GO decision.")
            logger.info("📋 Check 'data/audit_result.md' for repair instructions.")
            logger.info("📋 Returning to main menu. Fix issues and try again.")
            return
        else:
            logger.info("\n✅ PHASE 2 COMPLETE. Check 'data/audit_result.md' for the verdict.")
    except KeyboardInterrupt:
        logger.warning("⚠️  Phase 2 audit interrupted by user.")
        raise
    except Exception as e:
        logger.error(f"❌ Phase 2 audit failed: {e}")
        logger.info("📋 Returning to main menu.")
        return

if __name__ == "__main__":
    # For testing, you can point this to a dummy folder if the real one doesn't exist yet
    run_phase_2()