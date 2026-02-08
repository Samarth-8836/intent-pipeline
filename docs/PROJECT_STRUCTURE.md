# Intent Pipeline - Project Structure

```
intent-pipeline/
│
├── main.py                  # Main application - Run this!
├── ai_service.py           # OpenAI integration (modular & swappable)
├── intent_manager.py       # Intent versioning & storage
├── config.py               # Configuration settings (OpenAI API key, model)
├── config.example.py       # Configuration template
│
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
│
├── README.md              # Comprehensive documentation
├── QUICKSTART.md          # Get started in 4 steps
├── OPENAI_SETUP.md        # Detailed OpenAI configuration guide
├── PROJECT_STRUCTURE.md   # This file
│
├── examples.py            # Programmatic usage examples
├── test.py                # Verification tests (no API calls)
│
└── intents/               # Generated intent files (auto-created)
    ├── v1.json           # First intent
    ├── v2.json           # Second intent
    └── ...               # And so on
```

## File Purposes

### Core Application Files

**main.py**
- Entry point for the application
- Orchestrates the entire pipeline
- Handles user interaction
- Coordinates AI service and intent manager

**ai_service.py**
- OpenAI API integration
- Builds prompts with context
- Handles chat completions API calls
- Parses JSON responses
- **Supports OpenAI-compatible APIs** (Azure, OpenRouter, local LLMs)

**intent_manager.py**
- Manages intent versioning
- Handles file I/O
- Tracks version numbers
- Displays formatted summaries

**config.py**
- Centralized configuration
- **OpenAI API credentials** (key, base URL, model)
- Directory paths
- Model parameters (temperature, max tokens)

**config.example.py**
- Configuration template
- Shows all available options
- Safe to share (no secrets)

### Supporting Files

**requirements.txt**
- Python package dependencies
- Install with: `pip install -r requirements.txt`

**.gitignore**
- Git ignore patterns
- Excludes Python cache, virtual environments
- **Protects API keys from being committed**

### Documentation

**README.md**
- Complete documentation
- Architecture overview
- Usage examples
- Customization guide
- Troubleshooting

**QUICKSTART.md**
- Get started in 4 steps
- Quick reference
- Common tasks
- **OpenAI setup essentials**

**OPENAI_SETUP.md** ⭐ NEW
- Detailed OpenAI configuration
- Model selection guide
- Alternative providers (Azure, OpenRouter, local)
- Environment variables setup
- Cost optimization tips
- Troubleshooting guide

**PROJECT_STRUCTURE.md**
- This file
- Project organization
- File descriptions

**examples.py**
- Programmatic usage examples
- Demonstrates API usage
- Multiple scenarios

**test.py**
- Verification tests
- Works without API calls
- Validates installation
- Checks OpenAI configuration

### Generated Files

**intents/v*.json**
- Your intent specifications
- Automatically versioned
- Created when you run the pipeline

## Quick Commands

```bash
# Install
pip install -r requirements.txt

# Configure (REQUIRED)
# Edit config.py and add your OpenAI API key

# Run pipeline (interactive)
python main.py

# Run tests (no API key needed)
python test.py

# Run examples
python examples.py
```

## Architecture Highlights

### Separation of Concerns
- **main.py**: UI and orchestration
- **ai_service.py**: OpenAI integration only
- **intent_manager.py**: Storage only
- **config.py**: Settings only

### Easy Customization
- Change AI provider: Edit `config.py` (base URL and model)
- Use different models: Change `OPENAI_MODEL` in config
- Change storage: Edit `intent_manager.py`
- No changes to `main.py` needed!

### Security Best Practices
- Never commit API keys to git
- Use environment variables for secrets
- `.gitignore` protects sensitive files
- `config.example.py` for sharing configuration templates

### Extensible Design
- Add new AI providers (Azure, OpenRouter)
- Implement database storage
- Add web interface
- Integrate with CI/CD
