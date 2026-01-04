import os
import sys
import re
from crewai import Crew, Task, Process
from core.logger import logger

# --- PATH SETUP ---
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA_DIR = os.path.join(ROOT_DIR, 'data')
sys.path.append(ROOT_DIR)

# --- IMPORTS ---
from departments.executive.director import ExecutiveDept
from departments.design.scraper import DesignScraper
from departments.design.strategist import DesignStrategist
from departments.design.lead import DesignLead
from departments.engineering.lead import EngineeringLead
from departments.engineering.architect import ComponentArchitect
from departments.engineering.verifier import ArchitectureVerifier
from departments.engineering.config import StackConfigurator
from departments.engineering.implementation import ImplementationLead
# NEW IMPORT
from departments.qa.blueprint_verifier import BlueprintVerifier

def run_phase_1():
    logger.info("\n🚀 STARTING PHASE 1: RESEARCH, DESIGN & ENGINEERING BLUEPRINT")
    logger.info("================================================================")
    
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    # 1. Instantiate Design Agents ONCE
    scraper = DesignScraper().agent()
    strategist = DesignStrategist().agent()
    design_lead = DesignLead().agent()
    executive = ExecutiveDept()

    # ====================================================
    # 🕵️ SUB-CIRCUIT: NICHE DISCOVERY & VALIDATION
    # ====================================================
    # Updated Logic: Scraper -> Director -> User Confirmation -> Proceed
    
    niche_approved = False
    rejected_niches = []
    approved_niche_data = "" # Stores the approved concept to pass to Strategy
    
    logger.info("\n🕵️ INITIATING NICHE DISCOVERY PROTOCOL...")

    while not niche_approved:
        # Define Constraints based on rejection history
        avoid_instruction = ""
        if rejected_niches:
            avoid_instruction = f"IMPORTANT: The user has explicitly REJECTED the following concepts: {', '.join(rejected_niches)}. Do NOT suggest these again. Find a DIFFERENT market gap."

        # A. Scraper Task (Isolated)
        t_niche_research = Task(
            description=f"""
            Analyze 'data/theme_repository.txt'.
            Identify a commercially viable, professional dashboard/SaaS theme to build.
            
            {avoid_instruction}
            
            Output a 'Niche Recommendation Report' detailing:
            - The Niche Name
            - Target Audience
            - Core Features
            - Why it sells.
            """,
            expected_output="Niche Recommendation Report.",
            agent=scraper
        )

        # B. Run Mini-Crew
        niche_crew = Crew(
            agents=[scraper],
            tasks=[t_niche_research],
            verbose=True
        )
        
        niche_result = niche_crew.kickoff()
        niche_text = str(niche_result)

        logger.info("\n👮 DIRECTOR'S REVIEW (Niche Check)")
        # We assume Director reviews this text conceptually. 
        # Using a simple check here, or you can call executive.review_niche(niche_text) if that method exists.
        # For this script, we assume the Director reviews the *idea* before showing the user.
        # Since your ExecutiveDept likely requires a file or specific input, we will simulate the "Director's Pass"
        # by validating the output isn't empty/error before asking the user.
        
        if not niche_text or "error" in niche_text.lower():
            logger.warning("⚠️ Director found issues with the research. Retrying...")
            continue
            
        logger.info(f"\n🧩 PROPOSED NICHE:\n{niche_text}")
        
        # C. USER CONFIRMATION (The Gate)
        logger.info("\n------------------------------------------------")
        logger.info("⚠️  USER DECISION REQUIRED")
        user_input = input(">> Do you want to proceed with this Niche? (y/n): ").strip().lower()

        if user_input == 'y':
            logger.info("✅ Niche Confirmed. Locking target...")
            niche_approved = True
            approved_niche_data = niche_text
        else:
            logger.warning("❌ Niche Rejected by User. Rerouting research...")
            # Add specific keywords or the whole summary to the blocklist
            rejected_niches.append(f"Rejected Attempt #{len(rejected_niches)+1}") 

    # ====================================================
    # 🔄 THE DESIGN FEEDBACK LOOP (Strategy & Handoff)
    # ====================================================
    MAX_RETRIES = 3
    retry_count = 0
    approved = False
    director_feedback = ""

    while retry_count < MAX_RETRIES and not approved:
        if retry_count > 0:
            logger.info(f"\n🔁 REVISION ROUND {retry_count}/{MAX_RETRIES}")
            logger.info(f"📢 Implementing Feedback: {director_feedback}")

        tasks = []
        
        # Note: Scraper is DONE. We start directly with Strategy using the approved data.
        
        if retry_count == 0:
            # First run: Develop Strategy from Approved Niche
            t2_strategy = Task(
                description=f"""
                Develop the UX Strategy and Sitemap based on the APPROVED Niche Research below.
                
                [[APPROVED NICHE RESEARCH]]
                {approved_niche_data}
                """,
                expected_output="Strategy Document.",
                agent=strategist
            )
            tasks.append(t2_strategy)
            
            design_lead_context = [t2_strategy]
            design_lead_desc = """
            Compile the Strategy into the 'Master Design Handoff'.
            MUST include a 'Design Audit Report' section with a Score (0-100).
            """
        else:
            # Retry run: Design Lead fixes previous errors
            design_lead_context = [] 
            
            # --- FIX: Removed hardcoded (HRMS) instructions ---
            design_lead_desc = f"""
            Refine the existing 'Master Design Handoff' for the project:
            
            [[PROJECT CONTEXT]]
            {approved_niche_data} 
            
            **PREVIOUS DIRECTOR FEEDBACK (FIX THESE ISSUES):**
            {director_feedback}
            
            **CRITICAL:** You MUST maintain the original niche defined in the [[PROJECT CONTEXT]]. 
            Do NOT hallucinate a new project or switch topics.
            Ensure the 'Design Audit Report' score is updated to reflect these fixes.
            """

        t3_design_lead = Task(
            description=design_lead_desc,
            expected_output="A complete Markdown document containing the Design Handoff and Audit Report.",
            agent=design_lead,
            context=design_lead_context,
            output_file=os.path.join(DATA_DIR, "design_handoff.md")
        )
        tasks.append(t3_design_lead)

        # 3. Run Design Crew (Scraper removed, as they finished in the previous loop)
        design_crew = Crew(
            agents=[strategist, design_lead],
            tasks=tasks,
            verbose=True,
            process=Process.sequential
        )
        
        logger.info(f"...Running Design Crew (Attempt {retry_count + 1})...")
        design_crew.kickoff()

        # 4. Director Review (Design Handoff)
        logger.info("\n👮 DIRECTOR'S REVIEW")
        
        decision = ""
        try:
            # We wrap this because your Director class is force-quitting the script on failure
            decision = executive.review_phase_1()
            logger.info(f"Director's Verdict: {decision}")
        
        except SystemExit:
            # CATCH THE KILL SIGNAL
            logger.warning("⚠️  Director attempted to force-quit. Intercepting to start Repair Loop...")
            decision = "NO-GO"  # Force the variable so the loop triggers
            
        except Exception as e:
            logger.error(f"⚠️  Director Agent crashed: {e}")
            decision = "NO-GO"

        # Now the script is still alive, so this logic will actually run:
        if "NO-GO" in str(decision).upper():
            logger.warning("⚠️ Director Rejected the Design. Looping back for repairs...")
            
            # Use the captured output or a default message for feedback
            if len(str(decision)) > 10 and "NO-GO" not in str(decision):
                director_feedback = str(decision)
            else:
                director_feedback = "The Director rejected the design (Zero-Tolerance Policy). Review logs for details."
            
            retry_count += 1
        else:
            approved = True
            logger.info("✅ PROJECT APPROVED. Proceeding to Engineering...")

    
    if not approved:
        logger.error("❌ PROJECT HALTED. Max retries reached. Design Team failed to satisfy Director.")
        logger.info("👋 Exiting program...")
        sys.exit(0)


    # ====================================================
    # ⚙️ STEP 3: THE ENGINEERING SPRINT (Only runs if Approved)
    # ====================================================
    logger.info("\n⚙️ STARTING SUB-CREW: ENGINEERING")
    
    handoff_path = os.path.join(DATA_DIR, "design_handoff.md")
    if os.path.exists(handoff_path):
        with open(handoff_path, "r", encoding="utf-8") as f:
            design_content = f.read()
    else:
        logger.error(f"❌ Critical Error: {handoff_path} not found.")
        sys.exit(1)

    eng_lead = EngineeringLead().agent()
    architect = ComponentArchitect().agent()
    verifier = ArchitectureVerifier().agent()
    configurator = StackConfigurator().agent()
    imp_lead = ImplementationLead().agent()

    # Define Engineering Tasks
    task_blueprint = Task(
        description=f"""
        Analyze the Design Handoff below.
        Define the Next.js 15 Rendering Strategy and State Management.
        
        [[DESIGN HANDOFF]]
        {design_content}
        
        **STRICT OUTPUT RULES:**
        1. NO PLACEHOLDERS. Every section must be fully written out.
        2. DO NOT use unclosed code blocks.
        3. Structure the Markdown clearly with headers (#, ##, ###).
        4. If a section is "Standard", write it out anyway. Do not summarize.
        """,
        expected_output="A detailed, verbose Technical Blueprint Markdown file.",
        agent=eng_lead,
        output_file=os.path.join(DATA_DIR, "tech_blueprint.md")
    )

    task_arch = Task(
        description="Create the Atomic Component Tree and Feature Folder Structure.",
        expected_output="Component List.",
        agent=architect,
        context=[task_blueprint]
    )

    task_audit = Task(
        description="Audit the Architecture for 'Use Client' traps.",
        expected_output="Audit Report.",
        agent=verifier,
        context=[task_arch]
    )

    task_config = Task(
        description=f"""
        Extract Colors/Fonts. Generate package.json, tailwind.config.ts, and globals.css.
        [[DESIGN CONTENT]]
        {design_content}
        """,
        expected_output="Config Code Blocks.",
        agent=configurator
    )

    # --- FIX: Removed task_config from context to prevent token overflow ---
    task_prompts_1 = Task(
        description="""
        Create the first 3 Cursor Prompts:
        1. "01_setup.md"
        2. "02_atoms.md"
        3. "03_layout.md"
        Output using XML tags: <file name="filename"> content </file>
        """,
        expected_output="XML Prompts 1-3.",
        agent=imp_lead,
        context=[task_blueprint, task_arch] # Removed task_config
    )

    task_prompts_2 = Task(
        description="""
        Create the final 2 Cursor Prompts:
        4. "04_features.md" (Must include FULL implementation details for Auth, Dashboard, etc)
        5. "05_polish.md" (Animations, cleanup)
        
        **CRITICAL INSTRUCTION:**
        - You are generating file content for a dumb robot. 
        - DO NOT write "... content specific to sitemap ...". 
        - YOU MUST WRITE THE ACTUAL PROMPT CONTENT.
        - If the file is long, WRITE IT ALL. 
        - Zero laziness allowed.
        
        Output using XML tags: <file name="filename"> content </file>
        """,
        expected_output="XML Prompts 4-5 containing FULL text content.",
        agent=imp_lead,
        context=[task_blueprint, task_arch, task_prompts_1]
    )

    eng_crew = Crew(
        agents=[eng_lead, architect, verifier, configurator, imp_lead],
        tasks=[task_blueprint, task_arch, task_audit, task_config, task_prompts_1, task_prompts_2],
        verbose=True
    )
    
    logger.info("...Running Engineering Crew...")
    result = None
    try:
        result = eng_crew.kickoff()
        
        if result is None:
            logger.error("❌ Engineering Crew returned None. This usually means:")
            logger.error("  1. LLM API returned empty response")
            logger.error("  2. API key is invalid or expired")
            logger.error("  3. API rate limit exceeded")
            logger.error("  4. Network timeout")
            logger.error("💡 Please check your GOOGLE_API_KEY and try again.")
            sys.exit(1)
        
        # Check for failed tasks
        if hasattr(eng_crew, 'tasks'):
            failed_tasks = []
            for task in eng_crew.tasks:
                try:
                    # Check if task has a status attribute or error
                    if hasattr(task, 'status'):
                        if str(task.status).upper() in ['FAILED', 'ERROR', '❌']:
                            failed_tasks.append(task)
                    elif hasattr(task, 'error') and task.error:
                        failed_tasks.append(task)
                except:
                    pass
            
            if failed_tasks:
                logger.warning(f"⚠️  {len(failed_tasks)} task(s) may have failed. Continuing to extract output...")
                
    except Exception as e:
        logger.error(f"❌ Engineering Crew failed: {e}")
        logger.error("This might be due to:")
        logger.error("  1. LLM API issue - Check your GOOGLE_API_KEY")
        logger.error("  2. API rate limits - Wait a moment and try again")
        logger.error("  3. Network connectivity issues")
        logger.error("  4. Invalid API response format")
        logger.error(f"  5. Internal error: {type(e).__name__}")
        if result is None:
            sys.exit(1)

    # Artifact Generation
    output_dir = os.path.join(ROOT_DIR, "cursor_prompts")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    logger.info("\n💾 Extracting XML files from crew output...")
    
    # Safely extract output with error handling
    combined_output = ""
    task_outputs = []
    
    try:
        if result:
            combined_output = str(result)
        else:
            logger.warning("⚠️  Crew result is None or empty")
    except Exception as e:
        logger.warning(f"⚠️  Error converting result to string: {e}")
    
    # Try to access result attributes directly with error handling
    try:
        if hasattr(result, 'raw') and result.raw:
            combined_output += "\n\n" + str(result.raw)
    except Exception as e:
        logger.debug(f"Could not access result.raw: {e}")
    
    try:
        if hasattr(result, 'content') and result.content:
            combined_output += "\n\n" + str(result.content)
    except Exception as e:
        logger.debug(f"Could not access result.content: {e}")
    
    try:
        if hasattr(result, 'tasks_output') and result.tasks_output:
            combined_output += "\n\n" + str(result.tasks_output)
    except Exception as e:
        logger.debug(f"Could not access result.tasks_output: {e}")
    
    try:
        if hasattr(result, 'tasks') and result.tasks:
            for task_result in result.tasks:
                try:
                    if hasattr(task_result, 'output') and task_result.output:
                        combined_output += "\n\n" + str(task_result.output)
                    if hasattr(task_result, 'raw') and task_result.raw:
                        combined_output += "\n\n" + str(task_result.raw)
                except Exception as e:
                    logger.debug(f"Error accessing task_result attributes: {e}")
    except Exception as e:
        logger.debug(f"Could not access result.tasks: {e}")
    
    # Safely extract from task objects
    for task in [task_prompts_1, task_prompts_2]:
        try:
            if hasattr(task, 'output') and task.output:
                task_outputs.append(str(task.output))
        except Exception as e:
            logger.debug(f"Error accessing task.output for {task}: {e}")
        
        try:
            if hasattr(task, 'raw_output') and task.raw_output:
                task_outputs.append(str(task.raw_output))
        except Exception as e:
            logger.debug(f"Error accessing task.raw_output for {task}: {e}")
        
        try:
            if hasattr(task, 'result') and task.result:
                task_outputs.append(str(task.result))
        except Exception as e:
            logger.debug(f"Error accessing task.result for {task}: {e}")
        
        try:
            if hasattr(task, 'content') and task.content:
                task_outputs.append(str(task.content))
        except Exception as e:
            logger.debug(f"Error accessing task.content for {task}: {e}")
    
    # Try to get outputs from crew tasks
    try:
        if hasattr(eng_crew, 'tasks') and eng_crew.tasks:
            for task in eng_crew.tasks:
                if task in [task_prompts_1, task_prompts_2]:
                    try:
                        if hasattr(task, 'output') and task.output:
                            task_outputs.append(str(task.output))
                    except Exception as e:
                        logger.debug(f"Error accessing crew task.output: {e}")
                    
                    try:
                        if hasattr(task, 'raw_output') and task.raw_output:
                            task_outputs.append(str(task.raw_output))
                    except Exception as e:
                        logger.debug(f"Error accessing crew task.raw_output: {e}")
                    
                    try:
                        if hasattr(task, 'result') and task.result:
                            task_outputs.append(str(task.result))
                    except Exception as e:
                        logger.debug(f"Error accessing crew task.result: {e}")
    except Exception as e:
        logger.debug(f"Error accessing eng_crew.tasks: {e}")
    
    # Combine all outputs safely
    all_outputs = []
    if combined_output:
        all_outputs.append(combined_output)
    all_outputs.extend([str(out) for out in task_outputs if out])
    
    if not all_outputs:
        logger.error("❌ No output found from engineering crew. Tasks may have failed.")
        logger.error("Please check the logs above for LLM errors or API issues.")
        logger.info("💡 Tip: Check your GOOGLE_API_KEY and ensure you have API credits.")
        sys.exit(1)
    
    combined_text = "\n\n".join(all_outputs)
    
    # Clean up markdown code blocks
    combined_text = re.sub(r'```xml\s*', '', combined_text)
    combined_text = re.sub(r'```\s*$', '', combined_text, flags=re.MULTILINE)
    
    # Extract XML file tags
    pattern = r'<file\s+name=["\']([^"\']+)["\']>\s*(.*?)\s*</file>'
    matches = re.findall(pattern, combined_text, re.DOTALL | re.IGNORECASE)

    extracted_files = set()
    if matches:
        logger.info(f"✅ Found {len(matches)} files to extract...")
        for filename, content in matches:
            # --- FIX: Ignore generic placeholders ---
            if filename.lower() in ['filename', 'example.md', 'file.txt']:
                continue
            
            if filename in extracted_files:
                logger.warning(f"⚠️  Duplicate file {filename} found, skipping...")
                continue
            file_path = os.path.join(output_dir, filename)
            try:
                cleaned_content = content.strip()
                cleaned_content = cleaned_content.replace(r'\n', '\n')
                cleaned_content = cleaned_content.replace(r'\"', '"')
                
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(cleaned_content)
                logger.info(f"✅ Generated: {file_path}")
                extracted_files.add(filename)
            except Exception as e:
                logger.error(f"❌ Failed to write {file_path}: {e}")
    else:
        logger.warning("⚠️  No XML files found in output.")
        logger.warning("💡 This might mean the Cursor Prompt Architect task failed.")
        logger.warning("💡 Saving raw output for debugging...")
        error_file = os.path.join(output_dir, "ERROR_DUMP.md")
        try:
            with open(error_file, "w", encoding="utf-8") as f:
                f.write("# Raw Output Dump\n\n")
                f.write("## Combined Output\n\n")
                f.write(combined_text)
                f.write("\n\n## Task Outputs\n\n")
                for i, out in enumerate(task_outputs):
                    f.write(f"### Task Output {i+1}\n\n")
                    f.write(str(out))
                    f.write("\n\n")
            logger.info(f"📄 Raw output saved to: {error_file}")
        except Exception as e:
            logger.error(f"❌ Failed to save error dump: {e}")

    # ====================================================
    # 🕵️ STEP 4: FINAL BLUEPRINT VERIFICATION (The "Gatekeeper")
    # ====================================================
    # Only run verification if we successfully extracted files
    if extracted_files:
        logger.info("\n🕵️ STARTING FINAL VERIFICATION")
        
        # Check if required files exist before verification
        required_files = ['01_setup.md', '02_atoms.md', '03_layout.md', '04_features.md', '05_polish.md']
        missing_files = [f for f in required_files if f not in extracted_files]
        
        if missing_files:
            logger.warning(f"⚠️  Some prompt files are missing: {missing_files}")
            logger.warning("⚠️  Skipping verification. Please check the error logs above.")
        else:
            try:
                qa_verifier = BlueprintVerifier().agent()
                
                verify_task = Task(
                    description=f"""
                    Perform a Final Audit on the generated Cursor Prompts in '{output_dir}'.
                    
                    1. READ the 'Source of Truth' files:
                       - 'data/design_handoff.md'
                       - 'data/tech_blueprint.md'
                       
                    2. READ the 'Generated Prompts' in '{output_dir}':
                       - 01_setup.md
                       - 02_atoms.md
                       - 03_layout.md
                       - 04_features.md
                       - 05_polish.md
                       
                    3. VERIFY:
                       - Are all 5 prompt files present?
                       - Do the prompt instructions match the Tech Blueprint (e.g., State Management, Rendering Strategy)?
                       - Do the components match the Design Handoff?
                       
                    4. LAZINESS CHECK (CRITICAL):
                        - Open '04_features.md'. Does it contain phrases like "... content here ..." or "Specific to sitemap"?
                        - If it contains placeholders instead of real instructions, you MUST FAIL it.
                        - Check file size. If a file is < 100 words, FAIL it.
                       
                    5. OUTPUT:
                       - A strict 'PASS' or 'FAIL' verdict.
                       - If FAIL, list specific discrepancies.
                    """,
                    expected_output="Final Verification Report (PASS/FAIL).",
                    agent=qa_verifier
                )
                
                verify_crew = Crew(
                    agents=[qa_verifier],
                    tasks=[verify_task],
                    verbose=True
                )
                
                verify_result = verify_crew.kickoff()
                
                logger.info("\n📝 VERIFICATION VERDICT:")
                logger.info(verify_result)
                
                # Simple check on the result string for logging purposes
                if verify_result and "FAIL" in str(verify_result).upper():
                    logger.warning("⚠️  Phase 1 completed with WARNINGS. Check the verification report above.")
                else:
                    logger.info("🎉 PHASE 1 SUCCESS! All files verified and ready for Cursor AI.")
            except Exception as e:
                logger.error(f"❌ Verification failed: {e}")
                logger.warning("⚠️  Continuing despite verification failure...")
    else:
        logger.error("❌ No prompt files were generated. Cannot proceed with verification.")
        logger.error("💡 Please check the error logs above and ensure your API key is valid.")

    if extracted_files:
        logger.info(f"\n✅ Generated {len(extracted_files)} prompt file(s) in: {output_dir}/")
        logger.info("📋 Files:")
        for filename in sorted(extracted_files):
            logger.info(f"   - {filename}")
    else:
        logger.error("\n❌ No prompt files were generated.")
    
    logger.info("👋 Exiting program...")
    sys.exit(0)

if __name__ == "__main__":
    run_phase_1()