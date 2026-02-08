"""
Configuration file for Intent Pipeline
Modify these settings to customize the application behavior.
"""

# ==============================================================================
# OPENAI CONFIGURATION (REQUIRED)
# ==============================================================================

# OpenAI API Base URL
# You can use OpenAI's official API or any OpenAI-compatible endpoint
OPENAI_BASE_URL = "https://api.z.ai/api/coding/paas/v4"  # Base URL for OpenAI API
OPENAI_API_KEY = "fd1751e7c7384b048eecffb56b5b5327.QDDy7RB8OU25EGNe"  # REQUIRED: Set your OpenAI API key here
OPENAI_MODEL = "glm-4.7"  # Model to use (e.g., gpt-4o, gpt-4o-mini, gpt-4-turbo, gpt-3.5-turbo)

# Alternative OpenAI-compatible endpoints:
# - Azure OpenAI: "https://YOUR-RESOURCE.openai.azure.com"
# - OpenRouter: "https://openrouter.ai/api/v1"
# - Local LLMs: "http://localhost:1234/v1"

# ==============================================================================
# STORAGE CONFIGURATION
# ==============================================================================

# Root directory for all pipeline outputs
OUTPUTS_DIRECTORY = "./outputs"

# Individual checkpoint output directories (relative to OUTPUTS_DIRECTORY)
INTENTS_DIRECTORY = "intents"
BUSINESS_SCOPE_KPI_DIRECTORY = "business_scope_kpi"
CHAT_HISTORY_DIRECTORY = "chat_history"

# ==============================================================================
# AI MODEL PARAMETERS
# ==============================================================================

# Temperature: Controls randomness (0.0 = deterministic, 1.0 = creative)
AI_TEMPERATURE = 0.3  # Lower = more consistent, Higher = more creative (0.0 - 1.0)
AI_MAX_TOKENS = 2000  # Maximum tokens in AI response

# ==============================================================================
# CHECKPOINT CONFIGURATIONS
# ==============================================================================

CHECKPOINT_CONFIGS = {
    "intents": {
        "enabled": True,
        "name": "Intent Specification",
        "description": "Capture and structure project requirements",
        "requires_agents": False,
        "requires_human_approval": False,
        "output_directory": INTENTS_DIRECTORY,
    },
    
    "business_scope_kpi": {
        "enabled": True,
        "name": "Business Scope & KPIs",
        "description": "Define business objectives, scope, and success metrics",
        "requires_agents": True,
        "requires_human_approval": True,
        
        # Agent configuration
        "max_agents": 2,  # Maximum number of concurrent agents
        "discussion_mode": "sequential",  # "sequential" or "parallel"
        "max_agent_turns": 5,  # Max conversation turns between agents
        "max_human_iterations": 3,  # Max times human can request revisions
        "show_agent_conversation": False,  # Show full agent discussion to human
        
        # Output configuration
        "output_directory": BUSINESS_SCOPE_KPI_DIRECTORY,
        "output_schema": {
            "objective": "string - Clear business objective statement",
            "scope": {
                "in_scope": "array - What is included in this project",
                "out_of_scope": "array - What is explicitly excluded"
            },
            "kpis": "array - Key Performance Indicators to measure success"
        },
        
        # Checkpoint-specific instructions
        "instructions": """
        Define a lean but complete business objective that covers the pre-MVP stage.
        Focus on the absolute minimum features needed to prove the core concept works.
        Think: What's essential for the app to function at the most basic level?
        
        Guidelines:
        - Objective should be business-focused, not technical
        - Scope should clearly define boundaries
        - KPIs should be measurable and relevant
        - Keep it lean but ensure nothing critical is missing
        """
    }
}

# Pipeline execution order (list of checkpoint names in sequence)
PIPELINE_EXECUTION_ORDER = [
    "intents",
    "business_scope_kpi",
    # Future checkpoints will be added here
]
