# Intent Pipeline - Modular AI Agent Collaboration System

A production-ready pipeline system for capturing project requirements and defining business objectives through AI agent collaboration.

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure OpenAI API
# Edit config.py and add your API key:
OPENAI_API_KEY = "sk-proj-xxxxxxxxxxxxxxxxxxxxx"

# 3. Run the pipeline
python pipeline.py
```

## 📋 What This Does

The pipeline consists of checkpoints that run sequentially:

### Checkpoint 0: Intent Specification
- Collects user input about current state, desired state, and constraints
- Uses AI to structure into JSON format
- **Output**: `outputs/intents/v1.json`

### Checkpoint 1: Business Scope & KPIs
- Uses AI agents that collaborate to define:
  - 🎯 Business Objective (lean, pre-MVP focused)
  - 📦 Scope (what's in, what's out)
  - 📊 KPIs (measurable success metrics)
- Human reviews and can iterate with feedback
- **Output**: `outputs/business_scope_kpi/v1.json`

## 📁 Project Structure

```
intent-pipeline/
│
├── pipeline.py                    # ⭐ Main entry point - RUN THIS!
├── config.py                      # Configuration (set your API key here)
├── config.example.py              # Configuration template (safe to share)
├── ai_service.py                  # OpenAI API integration
├── requirements.txt               # Python dependencies
├── .gitignore                     # Git ignore rules
│
├── checkpoints/                   # Pipeline stages
│   ├── __init__.py
│   ├── base_checkpoint.py        # Abstract base class
│   ├── checkpoint_intents.py     # Checkpoint 0: Intents
│   └── checkpoint_business.py    # Checkpoint 1: Business Scope & KPIs
│
├── agents/                        # AI agent collaboration system
│   ├── __init__.py
│   ├── meta_agent.py             # Creates specialized agents
│   ├── agent_orchestrator.py    # Manages agent discussions
│   └── moderator_agent.py        # Synthesizes final output
│
├── managers/                      # State and data management
│   ├── __init__.py
│   ├── checkpoint_output_manager.py  # Generic output manager
│   ├── chat_history_manager.py   # Conversation logging
│   └── intent_manager.py         # Legacy intent manager
│
├── docs/                          # Documentation
│   ├── GETTING_STARTED.md        # Quick start guide
│   ├── MODULAR_PIPELINE_GUIDE.md # Complete documentation
│   ├── WHATS_NEW.md              # What changed in this version
│   ├── OPENAI_SETUP.md           # OpenAI configuration guide
│   ├── README.md                 # Original README
│   ├── QUICKSTART.md             # Quick reference
│   ├── MIGRATION.md              # Migration from old version
│   └── PROJECT_STRUCTURE.md      # Architecture overview
│
└── outputs/                       # Generated outputs (auto-created)
    ├── intents/
    │   └── v1.json
    ├── business_scope_kpi/
    │   └── v1.json
    └── chat_history/
        └── *.json
```

## 🎯 Key Features

✅ **Modular Checkpoints** - Easy to add/remove/modify pipeline stages  
✅ **AI Agent Collaboration** - Multiple agents discuss to reach consensus  
✅ **Human-in-the-Loop** - Review and iterate on AI outputs  
✅ **Version Control** - All outputs properly versioned  
✅ **Chat History** - Full audit trail of agent discussions  
✅ **Configurable** - Control agent behavior per checkpoint  

## 📚 Documentation

- **[GETTING_STARTED.md](docs/GETTING_STARTED.md)** - Start here! Quick guide
- **[MODULAR_PIPELINE_GUIDE.md](docs/MODULAR_PIPELINE_GUIDE.md)** - Complete documentation
- **[WHATS_NEW.md](docs/WHATS_NEW.md)** - What's new in this version
- **[OPENAI_SETUP.md](docs/OPENAI_SETUP.md)** - OpenAI configuration help

## ⚙️ Configuration

All settings in `config.py`:

```python
# OpenAI API
OPENAI_BASE_URL = "https://api.openai.com/v1"
OPENAI_API_KEY = "your-api-key-here"  # ← SET THIS!
OPENAI_MODEL = "gpt-4o"  # or gpt-4o-mini

# Checkpoint configurations
CHECKPOINT_CONFIGS = {
    "business_scope_kpi": {
        "max_agents": 2,              # Max concurrent agents
        "discussion_mode": "sequential",  # or "parallel"
        "max_agent_turns": 5,         # Conversation depth
        "max_human_iterations": 3,    # Max feedback cycles
        # ... more settings
    }
}
```

## 🔧 Requirements

- Python 3.8+
- OpenAI API key ([Get one here](https://platform.openai.com/))
- `requests` library (installed via requirements.txt)

## 💡 Example Usage

```bash
$ python pipeline.py

PIPELINE EXECUTION
====================================
Pipeline Version: v1
Checkpoints to execute: 2
   1. Intent Specification
   2. Business Scope & KPIs

CHECKPOINT: Intent Specification
What is the current world status?
> Users struggle with task management across multiple apps

What is the desired status?
> Create a unified task management API

# ... AI processes ...

CHECKPOINT: Business Scope & KPIs

🎭 Creating specialized agents...
   Created 2 agents:
   - Business Strategist
   - Scope Architect

🔄 Starting sequential discussion...
# ... agents collaborate ...

⚖️ Moderator synthesizing final output...

BUSINESS SCOPE & KPIs v1
====================================
🎯 BUSINESS OBJECTIVE:
   Create a minimal task management API...

📦 SCOPE:
   In Scope:
   ✓ Basic CRUD operations
   ✓ Priority field
   
   Out of Scope:
   ✗ User authentication
   ✗ Advanced features

📊 KPIs:
   1. API handles all CRUD operations
   2. Priority field works correctly
   3. API responds within 200ms

Do you approve this output?
> accept

✅ PIPELINE COMPLETED SUCCESSFULLY!
```

## 🆕 Adding New Checkpoints

1. Create `checkpoints/checkpoint_yourname.py` extending `BaseCheckpoint`
2. Add configuration to `CHECKPOINT_CONFIGS` in `config.py`
3. Register in `pipeline.py` and `PIPELINE_EXECUTION_ORDER`

See [MODULAR_PIPELINE_GUIDE.md](docs/MODULAR_PIPELINE_GUIDE.md) for details.

## 🐛 Troubleshooting

### "OpenAI API key not configured"
- Edit `config.py` and set your API key
- Get one at https://platform.openai.com/

### "Module not found" errors
```bash
pip install -r requirements.txt
```

### Agent collaboration not working
- Check API key has credits
- Try a cheaper model: `OPENAI_MODEL = "gpt-4o-mini"`
- Increase `AI_TEMPERATURE` for more creativity

## 📖 Learn More

- [GETTING_STARTED.md](docs/GETTING_STARTED.md) - Quick tutorial
- [MODULAR_PIPELINE_GUIDE.md](docs/MODULAR_PIPELINE_GUIDE.md) - Full guide
- [OPENAI_SETUP.md](docs/OPENAI_SETUP.md) - API setup details

## 🎉 What's Next?

This modular system makes it easy to add more checkpoints:

- ✅ Checkpoint 0: Intents
- ✅ Checkpoint 1: Business Scope & KPIs
- ⬜ Checkpoint 2: Technical Architecture
- ⬜ Checkpoint 3: User Stories
- ⬜ Checkpoint 4: API Design
- ⬜ And more...

Each checkpoint is independent and can be added without affecting others!

## 📝 License

Open source - customize as needed for your projects.

---

**Ready to start?** Run `python pipeline.py` and follow the prompts! 🚀
