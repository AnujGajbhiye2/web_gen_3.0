# SmartLogger configuration

import logging
import sys
import os
import re
from logging.handlers import RotatingFileHandler

class TeeStream:
    """
    A stream that writes to both stdout/stderr AND a log file.
    This captures all print() statements and CrewAI verbose output.
    """
    def __init__(self, original_stream, log_file_handler):
        self.original_stream = original_stream
        self.log_file_handler = log_file_handler
        self._logging = False  # Prevent infinite loops
        self._last_line = ""  # Track last line to avoid duplicates
        self._current_section = None  # Track current section (Agent, Task, Final Answer, etc.)
        self._section_buffer = []  # Buffer for multi-line sections
        self._seen_content = set()  # Track seen content to avoid duplicates
        self._max_seen_content = 1000  # Limit size to prevent memory issues
    
    def _should_filter_line(self, line):
        """Filter out noisy CrewAI formatting and empty lines."""
        stripped = line.strip()
        
        # Skip empty lines
        if not stripped:
            return True
        
        # Skip box-drawing characters and decorative lines (only if they contain no text)
        if re.match(r'^[\s┌─│└┐┘├┤┬┴┼═║╔╗╚╝╠╣╦╩╬─━┃┏┓┗┛┣┫┳┻╋]*$', stripped):
            return True
        
        # Skip lines that are just separators
        if re.match(r'^[\s─═━]*$', stripped):
            return True
        
        # Skip repetitive CrewAI status messages
        if any(pattern in stripped for pattern in [
            'Crew Execution Started',
            'Crew Execution Completed',
            'Crew Completion',
            'Task Completion',
            'Tracing Status',
            'Info: Tracing is disabled',
            'To enable tracing',
            'Set tracing=True',
            'Set CREWAI_TRACING_ENABLED',
            'Run: crewai traces enable',
        ]):
            return True
        
        # Skip lines that are just metadata headers without content
        if re.match(r'^(Name|ID|Status|Tool Args|Crew):\s*$', stripped):
            return True
        
        # Skip UUID-only lines (task IDs, crew IDs)
        if re.match(r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$', stripped, re.I):
            return True
        
        return False
    
    def _get_section_separator(self, section_name):
        """Generate a visual separator for sections."""
        return f"\n{'='*70}\n{section_name}\n{'='*70}\n"
    
    def _format_highlighted_section(self, title, content, char='='):
        """Format a section with prominent highlighting."""
        border = char * 70
        return f"\n{border}\n>>> {title} <<<\n{border}\n{content}\n{border}\n"
    
    def _format_status_message(self, message):
        """Format status messages with visual emphasis."""
        return f"\n{'▶'*35}\n>>> STATUS: {message} <<<\n{'▶'*35}\n"
    
    def _clean_crewai_output(self, text):
        """Clean and format CrewAI verbose output for readability with section separation."""
        # Strip ANSI color codes
        clean_text = re.sub(r'\033\[[0-9;]*m', '', text)
        
        # Remove box-drawing characters
        clean_text = re.sub(r'[┌─│└┐┘├┤┬┴┼═║╔╗╚╝╠╣╦╩╬━┃┏┓┗┛┣┫┳┻╋]', '', clean_text)
        
        # Split into lines and process
        lines = clean_text.split('\n')
        output_sections = []
        current_section_lines = []
        current_section_type = None
        last_final_content = None  # Track last Final Answer/Output to avoid duplicates
        
        for line in lines:
            stripped = line.strip()
            
            # Skip filtered lines
            if self._should_filter_line(stripped):
                continue
            
            # Clean up common CrewAI patterns
            stripped = re.sub(r'^\|+\s*|\s*\|+$', '', stripped)
            stripped = stripped.strip()
            
            if not stripped:
                continue
            
            # Detect section headers (with or without content)
            section_match = re.match(r'^(Agent|Task|Final Answer|Final Output):\s*(.*)', stripped)
            if section_match:
                # Save previous section if it exists
                if current_section_type and current_section_lines:
                    section_content = '\n'.join(current_section_lines).strip()
                    if section_content:
                        # Special handling for Final Answer/Output - only keep one
                        if current_section_type in ['Final Answer', 'Final Output']:
                            # Normalize content (remove extra whitespace) for comparison
                            normalized = ' '.join(section_content.split())
                            if normalized != last_final_content:
                                last_final_content = normalized
                                # Format as a prominently highlighted block
                                output_sections.append(self._format_highlighted_section(
                                    "AGENT OUTPUT", 
                                    section_content, 
                                    char='='
                                ))
                        else:
                            # Format single-line metadata with clear labels
                            if current_section_type == 'Agent':
                                output_sections.append(f"\n{'─'*70}\n▶ AGENT: {section_content}\n{'─'*70}\n")
                            elif current_section_type == 'Task':
                                output_sections.append(f"\n{'─'*70}\n▶ TASK: {section_content}\n{'─'*70}\n")
                            else:
                                output_sections.append(f"[{current_section_type.upper()}] {section_content}")
                
                # Start new section
                key, value = section_match.groups()
                current_section_type = key
                # If there's content on the same line, add it; otherwise wait for next lines
                if value and value.strip():
                    current_section_lines = [value.strip()]
                else:
                    current_section_lines = []
            else:
                # Check if this is a continuation of a multi-line section
                if current_section_type in ['Final Answer', 'Final Output']:
                    # Continue building the section - collect all lines
                    if stripped and stripped != self._last_line:
                        # Always add as a new line, we'll join them properly later
                        current_section_lines.append(stripped)
                        self._last_line = stripped
                elif current_section_type:
                    # Single-line section, replace content
                    if stripped and stripped != self._last_line:
                        current_section_lines = [stripped]
                        self._last_line = stripped
                else:
                    # Standalone line (not part of a section)
                    if stripped and stripped != self._last_line:
                        # Check for special markers that should be section headers
                        if any(marker in stripped for marker in ['Crew:', 'Task:', 'Agent Started', 'Completed', 'Agent Final Answer', 'Task Completed']):
                            # These are status markers, format them with emphasis
                            clean_marker = re.sub(r'[🚀📋🤖✅]', '', stripped).strip()
                            if clean_marker:
                                # Use simpler status format for better readability
                                output_sections.append(f"\n{'─'*70}\n▶ STATUS: {clean_marker}\n{'─'*70}\n")
                        else:
                            # Regular content - only add if not duplicate
                            if stripped not in self._seen_content:
                                # Limit size of seen content set
                                if len(self._seen_content) >= self._max_seen_content:
                                    self._seen_content.clear()  # Reset if too large
                                self._seen_content.add(stripped)
                                output_sections.append(stripped)
                        self._last_line = stripped
        
        # Save final section if it exists
        if current_section_type and current_section_lines:
            # For Final Answer/Output, join lines intelligently (preserve paragraphs)
            if current_section_type in ['Final Answer', 'Final Output']:
                # Join lines, but preserve paragraph breaks (empty lines or lines starting with capital after punctuation)
                section_content = ' '.join(current_section_lines).strip()
                # Normalize multiple spaces to single space, but preserve sentence structure
                section_content = re.sub(r'\s+', ' ', section_content)
            else:
                section_content = '\n'.join(current_section_lines).strip()
            
            if section_content:
                if current_section_type in ['Final Answer', 'Final Output']:
                    normalized = ' '.join(section_content.split())
                    if normalized != last_final_content:
                        last_final_content = normalized
                        # Format as a prominently highlighted block
                        output_sections.append(self._format_highlighted_section(
                            "AGENT OUTPUT", 
                            section_content, 
                            char='='
                        ))
                else:
                    if current_section_type == 'Agent':
                        output_sections.append(f"\n{'─'*70}\n▶ AGENT: {section_content}\n{'─'*70}\n")
                    elif current_section_type == 'Task':
                        output_sections.append(f"\n{'─'*70}\n▶ TASK: {section_content}\n{'─'*70}\n")
                    else:
                        output_sections.append(f"[{current_section_type.upper()}] {section_content}")
        
        return '\n'.join(output_sections) if output_sections else None
    
    def write(self, text):
        # Write to original stream (terminal) first
        self.original_stream.write(text)
        self.original_stream.flush()
        
        # Also write to log file (strip ANSI codes and filter noise)
        # Skip empty lines and prevent recursive logging
        if text.strip() and not self._logging:
            self._logging = True
            try:
                # Skip if it looks like a formatted log message (to avoid duplicates)
                if not re.match(r'^\s*(DEBUG|INFO|WARNING|ERROR|CRITICAL):', text):
                    # Clean and filter CrewAI verbose output
                    cleaned = self._clean_crewai_output(text)
                    
                    if cleaned:
                        # Write directly to file to avoid formatting and potential loops
                        if hasattr(self.log_file_handler, 'stream'):
                            # Get the formatter to format the message properly
                            formatter = self.log_file_handler.formatter
                            if formatter:
                                # Create a log record for proper formatting
                                record = logging.LogRecord(
                                    name="WebGen2.0.stdout",
                                    level=logging.INFO,
                                    pathname="",
                                    lineno=0,
                                    msg=cleaned,
                                    args=(),
                                    exc_info=None
                                )
                                formatted = formatter.format(record)
                                self.log_file_handler.stream.write(formatted + '\n')
                                self.log_file_handler.stream.flush()
                            else:
                                # No formatter, write raw (no timestamp)
                                self.log_file_handler.stream.write(
                                    f"INFO     | {cleaned}\n"
                                )
                                self.log_file_handler.stream.flush()
            except Exception:
                pass  # Silently fail to prevent crashes
            finally:
                self._logging = False
    
    def flush(self):
        self.original_stream.flush()
    
    def __getattr__(self, name):
        return getattr(self.original_stream, name)

class SmartLogger:
    """
    Robust Logger with:
    - Auto-rotation (prevents huge files)
    - Formatting alignment
    - Noise filtering (silences HTTP requests)
    - Handler cleanup (prevents duplicate logs)
    - Captures stdout/stderr (print statements, CrewAI verbose output)
    """
    
    # ANSI Color Codes for Terminal
    COLORS = {
        'DEBUG': '\033[94m',    # Blue
        'INFO': '\033[92m',     # Green
        'WARNING': '\033[93m',  # Yellow
        'ERROR': '\033[91m',    # Red
        'CRITICAL': '\033[95m', # Magenta
        'RESET': '\033[0m'
    }

    def __init__(self):
        # 1. Initialize Logger
        self.logger = logging.getLogger("WebGen2.0")
        self.logger.setLevel(logging.DEBUG)
        self.logger.propagate = False  # STOP propagation to prevent duplicates
        
        # 2. Clean start: Remove existing handlers to prevent "1, 2, 4 lines" bug
        if self.logger.hasHandlers():
            self.logger.handlers.clear()

        # 3. Setup Directories
        log_dir = "logs"
        os.makedirs(log_dir, exist_ok=True)
        
        # Filename with timestamp
        from datetime import datetime
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        log_file = os.path.join(log_dir, f"web_gen_{timestamp}.log")

        # 4. File Handler (Rotating)
        # Max size 5MB, keeps last 3 backups.
        self.file_handler = RotatingFileHandler(
            log_file, 
            maxBytes=5*1024*1024, 
            backupCount=3, 
            encoding='utf-8'
        )
        self.file_handler.setLevel(logging.DEBUG)
        # Structured format: Level | Message (no timestamp)
        file_fmt = logging.Formatter(
            '%(levelname)-8s | %(message)s'
        )
        self.file_handler.setFormatter(file_fmt)

        # 5. Store original streams before replacing
        self._original_stdout = sys.stdout
        self._original_stderr = sys.stderr
        
        # 6. Console Handler (use original stdout to avoid circular logging)
        console_handler = logging.StreamHandler(self._original_stdout)
        console_handler.setLevel(logging.INFO) # Keep terminal clean
        console_fmt = self.ColoredFormatter('%(levelname)s: %(message)s')
        console_handler.setFormatter(console_fmt)

        # 7. Add Handlers
        self.logger.addHandler(self.file_handler)
        self.logger.addHandler(console_handler)
        
        # 8. Capture stdout/stderr to log file
        # This captures print() statements and CrewAI verbose output
        # Must be done AFTER console_handler is created to avoid circular logging
        sys.stdout = TeeStream(self._original_stdout, self.file_handler)
        sys.stderr = TeeStream(self._original_stderr, self.file_handler)
        
        # 9. Silence Noisy Libraries
        # These libraries often spam logs with HTTP connections
        logging.getLogger("httpcore").setLevel(logging.WARNING)
        logging.getLogger("httpx").setLevel(logging.WARNING)
        logging.getLogger("urllib3").setLevel(logging.WARNING)
        logging.getLogger("googleapiclient").setLevel(logging.WARNING)

    class ColoredFormatter(logging.Formatter):
        def format(self, record):
            log_msg = super().format(record)
            color = SmartLogger.COLORS.get(record.levelname, SmartLogger.COLORS['RESET'])
            return f"{color}{log_msg}{SmartLogger.COLORS['RESET']}"

    def get_logger(self):
        return self.logger

# Global Instance
logger = SmartLogger().get_logger()