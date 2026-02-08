# Complete File Structure Guide

This document lists EVERY file needed for the Intent Pipeline project.
Copy this entire structure to run the project.

## Directory Structure

```
intent-pipeline/
├── README.md                              # Main project README
├── pipeline.py                            # Main entry point
├── config.py                              # Configuration file (ADD YOUR API KEY HERE)
├── config.example.py                      # Config template (safe to share)
├── ai_service.py                          # OpenAI API integration
├── requirements.txt                       # Python dependencies
├── .gitignore                             # Git ignore rules
│
├── checkpoints/                           # Pipeline checkpoint implementations
│   ├── __init__.py                       # Makes it a Python package
│   ├── base_checkpoint.py                # Abstract base class
│   ├── checkpoint_intents.py             # Checkpoint 0: Intent specification
│   └── checkpoint_business.py            # Checkpoint 1: Business scope & KPIs
│
├── agents/                                # AI agent collaboration system
│   ├── __init__.py                       # Makes it a Python package
│   ├── meta_agent.py                     # Creates specialized agents
│   ├── agent_orchestrator.py            # Manages agent discussions
│   └── moderator_agent.py                # Synthesizes agent outputs
│
├── managers/                              # State and data management
│   ├── __init__.py                       # Makes it a Python package
│   ├── checkpoint_output_manager.py      # Generic output manager
│   ├── chat_history_manager.py           # Conversation history logging
│   └── intent_manager.py                 # Legacy intent manager
│
├── docs/                                  # Documentation
│   ├── README.md                         # Original comprehensive README
│   ├── GETTING_STARTED.md                # Quick start tutorial
│   ├── MODULAR_PIPELINE_GUIDE.md         # Complete pipeline documentation
│   ├── WHATS_NEW.md                      # Version changes and new features
│   ├── OPENAI_SETUP.md                   # OpenAI configuration guide
│   ├── QUICKSTART.md                     # Quick reference guide
│   ├── MIGRATION.md                      # Migration from previous version
│   └── PROJECT_STRUCTURE.md              # Architecture documentation
│
└── outputs/                               # Auto-created at runtime
    ├── intents/                          # Intent specification outputs
    │   └── v*.json                       # Versioned intent files
    ├── business_scope_kpi/               # Business scope outputs
    │   └── v*.json                       # Versioned business files
    └── chat_history/                     # Agent conversation logs
        └── *.json                        # Chat session logs
```

## File Count Summary

- **Root level**: 7 files
- **checkpoints/**: 4 files (1 __init__ + 3 modules)
- **agents/**: 4 files (1 __init__ + 3 modules)
- **managers/**: 4 files (1 __init__ + 3 modules)
- **docs/**: 8 documentation files
- **Total**: 27 files (before running pipeline)

## Critical Files (Must Configure)

1. **config.py** - MUST set your OpenAI API key
2. **requirements.txt** - Install dependencies first

## Auto-Created Directories

These are created automatically when you run the pipeline:
- `outputs/`
- `outputs/intents/`
- `outputs/business_scope_kpi/`
- `outputs/chat_history/`

## Installation Steps

1. Download/copy the entire `intent-pipeline/` directory
2. Navigate to the directory: `cd intent-pipeline`
3. Install dependencies: `pip install -r requirements.txt`
4. Configure API key in `config.py`
5. Run: `python pipeline.py`

## Verification Checklist

After downloading, verify you have:

### Root Files
- [ ] README.md
- [ ] pipeline.py
- [ ] config.py
- [ ] config.example.py
- [ ] ai_service.py
- [ ] requirements.txt
- [ ] .gitignore

### Checkpoints Directory
- [ ] checkpoints/__init__.py
- [ ] checkpoints/base_checkpoint.py
- [ ] checkpoints/checkpoint_intents.py
- [ ] checkpoints/checkpoint_business.py

### Agents Directory
- [ ] agents/__init__.py
- [ ] agents/meta_agent.py
- [ ] agents/agent_orchestrator.py
- [ ] agents/moderator_agent.py

### Managers Directory
- [ ] managers/__init__.py
- [ ] managers/checkpoint_output_manager.py
- [ ] managers/chat_history_manager.py
- [ ] managers/intent_manager.py

### Docs Directory
- [ ] docs/README.md
- [ ] docs/GETTING_STARTED.md
- [ ] docs/MODULAR_PIPELINE_GUIDE.md
- [ ] docs/WHATS_NEW.md
- [ ] docs/OPENAI_SETUP.md
- [ ] docs/QUICKSTART.md
- [ ] docs/MIGRATION.md
- [ ] docs/PROJECT_STRUCTURE.md

## Quick Test

After setup, test the installation:

```bash
# Test imports (no API calls)
python -c "from checkpoints import CheckpointIntents, CheckpointBusinessScopeKPI; print('✓ Checkpoints OK')"
python -c "from agents import MetaAgent, ModeratorAgent, AgentOrchestrator; print('✓ Agents OK')"
python -c "from managers import CheckpointOutputManager, ChatHistoryManager; print('✓ Managers OK')"
```

All should print "OK" messages.

## Ready to Run?

```bash
python pipeline.py
```

Follow the prompts to create your first pipeline!
