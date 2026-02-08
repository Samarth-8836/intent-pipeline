# Intent Pipeline

A simple, extensible Python pipeline for capturing and processing project intents using AI intelligence.

## Overview

This pipeline helps you define and evolve project requirements by:
1. Collecting user inputs about current status, desired outcomes, and constraints
2. Using AI to convert natural language into structured JSON specifications
3. Maintaining version-controlled intent history
4. Supporting both greenfield projects and iterative modifications

## Features

- ✅ **AI-Powered Processing**: Automatically converts user inputs into structured JSON
- ✅ **Version Control**: Each intent is saved with incremental versioning (v1.json, v2.json, etc.)
- ✅ **Greenfield & Modification Support**: Handles both new projects and enhancements to existing ones
- ✅ **Separation of Concerns**: Modular architecture for easy customization
- ✅ **Constraint Tracking**: Automatically merges and maintains constraints across versions
- ✅ **Easy AI Provider Swapping**: Change AI services without touching core logic

## Architecture

```
├── main.py              # Main pipeline orchestration
├── ai_service.py        # AI integration (easily swappable)
├── intent_manager.py    # Intent versioning and storage
├── config.py            # Configuration settings
├── requirements.txt     # Python dependencies
└── intents/            # Generated intent files (auto-created)
    ├── v1.json
    ├── v2.json
    └── ...
```

## Installation

1. **Clone or download the files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure OpenAI** (REQUIRED):
   
   Open `config.py` and set your OpenAI API key:
   ```python
   OPENAI_API_KEY = "sk-proj-xxxxxxxxxxxxxxxxxxxxx"  # Your API key
   OPENAI_MODEL = "gpt-4o"  # Or gpt-4o-mini, gpt-3.5-turbo, etc.
   ```
   
   **See [OPENAI_SETUP.md](OPENAI_SETUP.md) for detailed configuration guide**
   
   Don't have an API key? Get one at [platform.openai.com](https://platform.openai.com/)

4. **Optional**: Customize other settings in `config.py`

## Usage

### Running the Pipeline

```bash
python main.py
```

The program will:
1. Detect if this is a new or existing project
2. Ask you 3 questions:
   - What is the current world status?
   - What is the desired status?
   - Any constraints?
3. Process your inputs using AI
4. Save the structured intent as a versioned JSON file

### Example Sessions

#### Greenfield Project (New Project)

```
INTENT PIPELINE - CHECKPOINT 0
================================================================

🆕 No existing project detected.
This will be treated as a greenfield project.

Please answer the following questions:

1️⃣  What is the current world status?
    > People are locked into apps for simple task management

2️⃣  What is the desired status?
    > Build a task management API backend that users can customize

3️⃣  Any constraints?
    > Budget: $3000, use FastAPI and Python

🤖 Processing inputs with AI...
✓ Intent saved to: ./intents/v1.json

================================================================
INTENT v1 SUMMARY
================================================================

📋 Desired State:
   Build a task management API as a backend where users can create, 
   update, and list tasks.

📍 Current State:
   None

💡 Change Reason:
   Users forced with default app's UI and functionality when 
   choosing a task management app.

⚙️  Constraints:
   • Budget: $3000
   • Programming Language: Python
   • Backend API Technology: FastAPI

================================================================

✅ Intent pipeline completed successfully!
```

#### Modification (Enhancement)

```
INTENT PIPELINE - CHECKPOINT 0
================================================================

📁 Existing project detected (v1)
This will be treated as a modification/enhancement.

Please answer the following questions:

1️⃣  What is the current world status?
    > People can create tasks but don't know what priority to complete them in

2️⃣  What is the desired status?
    > Add priority field to tasks

3️⃣  Any constraints?
    > 

📜 Previous project state:
   Desired State: Build a task management API backend...

🤖 Processing inputs with AI...
✓ Intent saved to: ./intents/v2.json

================================================================
INTENT v2 SUMMARY
================================================================

📋 Desired State:
   Add a priority field to tasks

📍 Current State:
   /intents/v1.json - System able to create, update, and list 
   tasks as API endpoints

💡 Change Reason:
   able to create tasks but priority for completion is unknown

⚙️  Constraints:
   • Budget: $3000
   • Programming Language: Python
   • Backend API Technology: FastAPI

================================================================

✅ Intent pipeline completed successfully!
```

## JSON Schema

Each intent is stored as JSON with the following structure:

```json
{
  "desired_state": "string (REQUIRED, 1-5000 characters)",
  "current_state": "string (REQUIRED, 1-5000 characters)",
  "change_reason": "string (REQUIRED, 1-5000 characters)",
  "constraints": ["array of strings (OPTIONAL)"]
}
```

### Field Descriptions

- **desired_state**: What should be built or changed
- **current_state**: "None" for greenfield, or summary of existing system for modifications
- **change_reason**: Why this change is needed (derived from "current world status")
- **constraints**: Technical, budget, timeline, or other limitations

## Customization

### Changing AI Provider

The application uses OpenAI by default, but you can easily switch to other providers:

**Using Azure OpenAI:**
```python
# In config.py
OPENAI_BASE_URL = "https://YOUR-RESOURCE.openai.azure.com"
OPENAI_API_KEY = "your-azure-api-key"
OPENAI_MODEL = "gpt-4"  # Your deployment name
```

**Using OpenRouter (access multiple models):**
```python
# In config.py
OPENAI_BASE_URL = "https://openrouter.ai/api/v1"
OPENAI_API_KEY = "sk-or-xxxxxxxxxxxxx"
OPENAI_MODEL = "openai/gpt-4o"  # or anthropic/claude-3.5-sonnet
```

**Using Local LLMs (LM Studio, Ollama):**
```python
# In config.py
OPENAI_BASE_URL = "http://localhost:1234/v1"
OPENAI_API_KEY = "not-needed"
OPENAI_MODEL = "llama-3.1-8b"
```

**See [OPENAI_SETUP.md](OPENAI_SETUP.md) for complete configuration guide**

### Customizing Storage Location

Edit `config.py`:
```python
INTENTS_DIRECTORY = "/path/to/your/intents"
```

### Adjusting AI Behavior

Edit `config.py`:
```python
AI_TEMPERATURE = 0.5  # More creative responses
AI_MAX_TOKENS = 3000  # Longer responses
```

## Project Structure Details

### main.py
- Orchestrates the entire pipeline
- Collects user inputs
- Coordinates AI service and intent manager
- Provides user-friendly interface

### ai_service.py
- Handles all AI API interactions
- Builds prompts with context
- Parses AI responses
- **Completely independent** - easy to swap providers

### intent_manager.py
- Manages intent versioning
- Handles file I/O operations
- Provides version tracking
- Displays formatted summaries

### config.py
- Centralizes all configuration
- Makes customization easy
- No code changes needed for common adjustments

## Advanced Usage

### Viewing All Intents

After running the pipeline, you can view all stored intents:

```python
from intent_manager import IntentManager
import config

manager = IntentManager(config.INTENTS_DIRECTORY)
latest_version = manager.get_latest_version()

for version in range(1, latest_version + 1):
    intent = manager.load_intent(version)
    manager.display_intent_summary(intent, version)
```

### Loading Specific Intent

```python
from intent_manager import IntentManager
import config

manager = IntentManager(config.INTENTS_DIRECTORY)
intent_v2 = manager.load_intent(2)  # Load version 2
```

### Programmatic Usage

```python
from ai_service import AIService
from intent_manager import IntentManager
import config

# Initialize services
ai = AIService()
manager = IntentManager(config.INTENTS_DIRECTORY)

# Process intent
intent = ai.process_intent(
    current_world_status="Users can't prioritize tasks",
    desired_status="Add priority levels",
    constraints="Must be backward compatible",
    previous_intent=manager.get_latest_intent()
)

# Save
manager.save_intent(intent)
```

## Troubleshooting

### AI API Connection Issues

1. Check your internet connection
2. Verify the API URL in `config.py`
3. Check if authentication is required
4. Review error messages for specific issues

### JSON Parsing Errors

If the AI returns invalid JSON:
1. The code attempts to extract JSON from markdown code blocks
2. Check the raw AI response in error messages
3. Adjust `AI_TEMPERATURE` to a lower value for more consistent output
4. Modify the prompt in `_build_prompt()` to be more specific

### Version Conflicts

Intent versions are automatically managed. If you need to reset:
```bash
rm -rf ./intents  # Delete all intents (careful!)
```

## Best Practices

1. **Be Specific**: Provide clear, detailed answers to the 3 questions
2. **Constraints Matter**: Always specify technical, budget, or timeline constraints
3. **Iterative Approach**: Make small, incremental changes rather than large jumps
4. **Review Output**: Always review the generated JSON to ensure accuracy
5. **Version Control**: Keep your intents directory in git for better tracking

## Contributing

To extend this pipeline:

1. **Add new AI providers**: Create a new class inheriting from `AIService`
2. **Custom storage**: Modify `IntentManager` to use databases instead of files
3. **Validation**: Add schema validation in `_parse_ai_response()`
4. **UI Integration**: Replace console I/O with web forms or GUI

## License

This is open source software. Customize as needed for your use case.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the code comments
3. Modify as needed - the code is designed to be readable and extensible
