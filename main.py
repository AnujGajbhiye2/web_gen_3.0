import sys
import os
import signal
import atexit

# Add the current directory to sys.path to ensure modules are found
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.logger import logger
from departments.executive.director import ExecutiveDept

# Global shutdown flag
_shutdown_requested = False
_force_exit_count = 0

# --- IMPORT PHASES ---
# We use a try/except block so the script doesn't crash if you haven't saved the files yet.
try:
    from phases.phase_1 import run_phase_1
except ImportError as e:
    logger.warning(f"⚠️ Could not import Phase 1: {e}")
    run_phase_1 = None

try:
    from phases.phase_2 import run_phase_2
except ImportError as e:
    logger.warning(f"⚠️ Could not import Phase 2: {e}")
    run_phase_2 = None

def print_banner():
    print(r"""
    ██████╗ ██╗██████╗ ███████╗ ██████╗████████╗ ██████╗ ██████╗ 
    ██╔══██╗██║██╔══██╗██╔════╝██╔════╝╚══██╔══╝██╔═══██╗██╔══██╗
    ██║  ██║██║██████╔╝█████╗  ██║        ██║   ██║   ██║██████╔╝
    ██║  ██║██║██╔══██╗██╔══╝  ██║        ██║   ██║   ██║██╔══██╗
    ██████╔╝██║██║  ██║███████╗╚██████╗   ██║   ╚██████╔╝██║  ██║
    ╚═════╝ ╚═╝╚═╝  ╚═╝╚══════╝ ╚═════╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝
          🚀 AI AGENCY ORCHESTRATOR | POWERED BY GEMINI 2.0
    """)

def signal_handler(signum, frame):
    """Handle shutdown signals gracefully."""
    global _shutdown_requested, _force_exit_count
    signal_name = signal.Signals(signum).name
    
    _force_exit_count += 1
    
    if _force_exit_count >= 2:
        logger.warning(f"\n⚠️  Force exit requested ({signal_name}). Exiting immediately...")
        print("\n⚠️  Force exit! Terminating...")
        sys.exit(1)
    
    logger.info(f"\n⚠️  Received {signal_name} signal. Initiating graceful shutdown...")
    _shutdown_requested = True
    print("\n⚠️  Shutdown requested. Finishing current operation...")
    print("   (Press Ctrl+C again to force exit)")

def cleanup():
    """Cleanup function called on exit."""
    logger.info("🧹 Performing cleanup...")
    logger.info("👋 Shutdown complete. Goodbye!")

def register_signal_handlers():
    """Register signal handlers for graceful shutdown."""
    # Handle SIGINT (Ctrl+C)
    signal.signal(signal.SIGINT, signal_handler)
    
    # Handle SIGTERM (termination signal)
    if hasattr(signal, 'SIGTERM'):
        signal.signal(signal.SIGTERM, signal_handler)
    
    # Register cleanup function
    atexit.register(cleanup)

def main():
    global _shutdown_requested, _force_exit_count
    
    # Register signal handlers for graceful shutdown
    register_signal_handlers()
    
    print_banner()
    
    # Initialize the Director
    try:
        executive = ExecutiveDept()
    except Exception as e:
        logger.error(f"❌ Failed to initialize Director: {e}")
        return
    
    while not _shutdown_requested:
        try:
            # Reset force exit count for each new operation
            _force_exit_count = 0
            
            print("\n📊 COMMAND CENTER | AVAILABLE MISSIONS:")
            print("1. [PHASE 1] Start New Project (Research -> Design -> Engineering)")
            print("2. [PHASE 2] Audit Existing Code (QA -> Security -> SEO)")
            print("3. [EXECUTIVE] Interview the Director (Sanity Check)")
            print("4. [SYSTEM] Exit")
            
            choice = input("\n👉 Select Command (1-4): ").strip()
            
            if _shutdown_requested:
                break

            if choice == "1":
                if run_phase_1:
                    try:
                        run_phase_1()
                    except KeyboardInterrupt:
                        logger.warning("⚠️  Phase 1 interrupted by user.")
                        _shutdown_requested = True
                        break
                    except Exception as e:
                        logger.error(f"❌ Phase 1 failed: {e}")
                else:
                    logger.error("❌ 'phases/phase_1.py' not found. Please save the file.")

            elif choice == "2":
                if run_phase_2:
                    # Default to the build folder in your blueprint
                    default_path = os.path.join(os.getcwd(), "builds", "theme_v1")
                    path_input = input(f"📂 Enter project path [Default: {default_path}]: ").strip()
                    target_path = path_input if path_input else default_path
                    
                    if _shutdown_requested:
                        break
                    
                    try:
                        run_phase_2(project_path=target_path)
                    except KeyboardInterrupt:
                        logger.warning("⚠️  Phase 2 interrupted by user.")
                        _shutdown_requested = True
                        break
                    except Exception as e:
                        logger.error(f"❌ Phase 2 failed: {e}")
                else:
                    logger.error("❌ 'phases/phase_2.py' not found. Please save the file.")

            elif choice == "3":
                logger.info("📞 Connecting to Director's Office...")
                try:
                    executive.run_test_mission()
                except KeyboardInterrupt:
                    logger.warning("⚠️  Director test interrupted by user.")
                    _shutdown_requested = True
                    break
                except Exception as e:
                    logger.error(f"❌ Director test failed: {e}")

            elif choice == "4":
                print("\n👋 Shutting down agents. Goodbye.")
                _shutdown_requested = True
                break
            
            else:
                print("❌ Invalid command. Please try again.")
                
        except KeyboardInterrupt:
            logger.warning("⚠️  Interrupted by user.")
            _shutdown_requested = True
            break
        except Exception as e:
            logger.error(f"❌ Unexpected error: {e}")
            if _shutdown_requested:
                break
    
    # Graceful exit
    logger.info("👋 Shutting down gracefully. Goodbye!")
    sys.exit(0)

if __name__ == "__main__":
    main()