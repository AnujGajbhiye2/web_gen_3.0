import os
from crewai.tools import tool

class RobustFileTools:
    
    @tool("Read File Content")
    def read_file(file_path: str):
        """
        Reads a file. SMART SEARCH: If a file isn't found at the exact path, 
        it automatically searches inside 'data/' and 'cursor_prompts/' directories.
        """
        # 1. Detect Project Root
        current_dir = os.getcwd()
        project_root = current_dir
        for _ in range(3):
            if os.path.exists(os.path.join(project_root, 'main.py')) or \
               os.path.exists(os.path.join(project_root, 'data')):
                break
            project_root = os.path.dirname(project_root)

        # 2. Define "Search Paths" (The Architecture Fix)
        # These are the folders where your agents are allowed/expected to look.
        search_dirs = ["", "data", "cursor_prompts", "builds"] 
        
        target_content = None
        found_path = None

        # 3. Smart Path Resolution
        # Try to find the file in root, then data, then cursor_prompts
        for directory in search_dirs:
            # Construct potential full path
            # We strip any leading folder names from input to avoid "data/data/file.md"
            clean_filename = os.path.basename(file_path) 
            potential_path = os.path.join(project_root, directory, clean_filename)
            
            if os.path.exists(potential_path):
                found_path = potential_path
                break
        
        # Fallback: If not found via smart search, try the exact path provided by agent
        if not found_path:
             direct_path = os.path.join(project_root, file_path)
             if os.path.exists(direct_path):
                 found_path = direct_path

        # 4. Read or Fail
        if not found_path:
            # Provide a helpful error listing where we looked
            return (f"Error: File '{file_path}' not found. "
                    f"Searched in project root and subdirectories: {search_dirs}. "
                    f"Please check the file name.")

        try:
            with open(found_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if not content:
                    return f"File '{os.path.basename(found_path)}' is empty."
                return content
        except Exception as e:
            return f"Error reading file: {str(e)}"

    @tool("List Project Files")
    def list_files(directory_path: str = "."):
        """
        Lists files in the project, prioritizing 'data' and 'cursor_prompts' directories.
        """
        ignored_dirs = {'node_modules', '.git', '.next', '__pycache__', '.venv', 'env', 'dist'}
        
        # Explicitly look for our key directories first
        priority_dirs = ['data', 'cursor_prompts']
        file_tree = []
        
        current_dir = os.getcwd()
        
        # Helper to walk a specific dir
        def walk_dir(start_path):
            results = []
            for root, dirs, files in os.walk(start_path):
                dirs[:] = [d for d in dirs if d not in ignored_dirs]
                for file in files:
                    # Create a readable relative path
                    rel_path = os.path.relpath(os.path.join(root, file), current_dir)
                    results.append(rel_path)
            return results

        # 1. Scan Priority Directories First
        for p_dir in priority_dirs:
            if os.path.exists(p_dir):
                file_tree.extend(walk_dir(p_dir))

        # 2. Scan Root (non-recursive or limited depth to save tokens)
        # Just list files in the root folder, avoiding deep generic traversal if possible
        try:
            root_files = [f for f in os.listdir(".") if os.path.isfile(f)]
            file_tree.extend(root_files)
        except:
            pass

        if not file_tree:
            return "No files found in data/, cursor_prompts/, or root."

        return "\n".join(file_tree[:100]) # Increased limit, prioritized content