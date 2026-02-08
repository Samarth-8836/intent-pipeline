"""
Configuration Example
Copy this to config.py and fill in your values.
"""

# ==============================================================================
# OPENAI CONFIGURATION (REQUIRED)
# ==============================================================================

# OpenAI API Base URL
# Default: Official OpenAI API
OPENAI_BASE_URL = "https://api.openai.com/v1"

# Alternatives:
# Azure OpenAI: "https://YOUR-RESOURCE.openai.azure.com"
# OpenRouter:   "https://openrouter.ai/api/v1"
# Local LLM:    "http://localhost:1234/v1"

# OpenAI API Key (REQUIRED)
# Get yours at: https://platform.openai.com/api-keys
OPENAI_API_KEY = "sk-proj-xxxxxxxxxxxxxxxxxxxxx"

# Model Selection
# Recommended options:
# - "gpt-4o"         - Best quality, balanced cost (~$0.01/intent)
# - "gpt-4o-mini"    - Best value, good quality (~$0.001/intent)
# - "gpt-3.5-turbo"  - Budget option (~$0.002/intent)
OPENAI_MODEL = "gpt-4o"

# For OpenRouter, use format: "provider/model"
# Examples: "openai/gpt-4o", "anthropic/claude-3.5-sonnet"

# For Azure OpenAI, use your deployment name
# Example: "gpt-4"

# ==============================================================================
# STORAGE CONFIGURATION
# ==============================================================================

# Directory where intent JSON files are stored
INTENTS_DIRECTORY = "./intents"

# ==============================================================================
# AI MODEL PARAMETERS
# ==============================================================================

# Temperature: Controls randomness (0.0 = deterministic, 1.0 = creative)
# Recommended: 0.3 for structured JSON output
AI_TEMPERATURE = 0.3

# Max Tokens: Maximum length of AI response
# Recommended: 2000 for typical intents
AI_MAX_TOKENS = 2000

# ==============================================================================
# SECURITY NOTE
# ==============================================================================
# NEVER commit your API key to version control!
# Consider using environment variables instead:
#
# import os
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your-default-key")
#
# Then create a .env file (which is gitignored):
# OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
