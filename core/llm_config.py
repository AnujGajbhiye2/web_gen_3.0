# Gemini LLM configuration

import os
from crewai import LLM
from dotenv import load_dotenv
from typing import Optional

# Load environment variables
load_dotenv()

# Model configurations for different job types
MODEL_CONFIGS = {
    "creative": {
        "model": "gemini/gemini-2.5-flash",  # Upgrade: Better grounding than 2.0
        "temperature": 0.9,
        "description": "For creative tasks: design, marketing, copywriting"
    },
    "technical": {
        "model": "gemini/gemini-2.5-pro",    # Upgrade: CRITICAL for coding accuracy
        "temperature": 0.2,                  # Lowered to 0.2 for stricter adherence
        "description": "For technical tasks: engineering, QA, code analysis"
    },
    "strategic": {
        "model": "gemini/gemini-2.5-pro",    # Upgrade: Better reasoning for planning
        "temperature": 0.7,
        "description": "For strategic tasks: executive, research, planning"
    },
    "default": {
        "model": "gemini/gemini-2.5-flash",  # Upgrade: Standard efficient model
        "temperature": 0.7,
        "description": "Default model for general tasks"
    }
}

# Department to job type mapping
DEPARTMENT_TO_JOB_TYPE = {
    "executive": "strategic",
    "design": "creative",
    "marketing": "creative",
    "engineering": "technical",
    "qa": "technical",
    "seo": "strategic",
    "research": "strategic",
    "default": "default"
}


def get_llm(job_type: Optional[str] = None, department: Optional[str] = None, 
            model: Optional[str] = None, temperature: Optional[float] = None):
    """
    Returns a configured Gemini LLM instance.
    
    Args:
        job_type: One of "creative", "technical", "strategic", or "default"
        department: Department name (e.g., "design", "engineering", "qa")
                   Will automatically map to appropriate job_type if provided
        model: Override model name directly (e.g., "gemini/gemini-2.0-flash")
        temperature: Override temperature directly (0.0-1.0)
    
    Returns:
        Configured LLM instance
    
    Examples:
        # Use department-based selection
        llm = get_llm(department="design")  # Uses creative model
        
        # Use job type directly
        llm = get_llm(job_type="technical")  # Uses technical model
        
        # Use default
        llm = get_llm()  # Uses default model
        
        # Override model directly
        llm = get_llm(model="gemini/gemini-2.0-flash", temperature=0.5)
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in .env file")
    
    # Determine which config to use
    config = None
    
    # If model is explicitly provided, use it directly
    if model:
        config = {
            "model": model,
            "temperature": temperature if temperature is not None else 0.7
        }
    else:
        # Determine job_type from department if provided
        if department and not job_type:
            job_type = DEPARTMENT_TO_JOB_TYPE.get(department.lower(), "default")
        
        # Get config for job_type
        if job_type and job_type in MODEL_CONFIGS:
            config = MODEL_CONFIGS[job_type].copy()
        else:
            config = MODEL_CONFIGS["default"].copy()
        
        # Override temperature if provided
        if temperature is not None:
            config["temperature"] = temperature
    
    return LLM(
        model=config["model"],
        api_key=api_key,
        temperature=config["temperature"],
        verbose=True
    )


def get_available_models():
    """
    Returns a list of available model configurations.
    """
    return {k: v["description"] for k, v in MODEL_CONFIGS.items()}