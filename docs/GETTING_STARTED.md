# Getting Started with Modular Pipeline

## What's New?

The pipeline is now **modular and extensible**! Each stage (checkpoint) is independent and can use AI agent collaboration.

## Quick Start

### 1. Setup (One Time)

```bash
# Install dependencies
pip install -r requirements.txt

# Configure OpenAI in config.py
OPENAI_API_KEY = "sk-proj-xxxxx"  # Your API key
OPENAI_MODEL = "gpt-4o"  # Or gpt-4o-mini
```

### 2. Run the Pipeline

```bash
python pipeline.py
```

That's it! The pipeline will guide you through each checkpoint.

## What Happens?

### Checkpoint 0: Define Intent

**You provide:**
- Current world status (the problem)
- Desired status (what you want)
- Constraints (budget, tech, timeline)

**Output:** Structured intent JSON

### Checkpoint 1: Business Scope & KPIs

**AI agents collaborate to define:**
- 🎯 Business Objective (lean, pre-MVP focused)
- 📦 Scope (what's in, what's out)
- 📊 KPIs (how to measure success)

**You review and:**
- Type `accept` to approve, or
- Provide feedback to iterate

**Example interaction:**
```
🎯 BUSINESS OBJECTIVE:
   Create a minimal task management API that allows users to create,
   read, update, and delete tasks with priority levels

📦 SCOPE:
   In Scope:
   ✓ Basic CRUD operations for tasks
   ✓ Priority field (high, medium, low)
   ✓ RESTful API endpoints

   Out of Scope:
   ✗ User authentication
   ✗ Task sharing/collaboration
   ✗ Advanced features (reminders, attachments, etc.)

📊 KPIs:
   1. API can create, read, update, delete tasks successfully
   2. Priority field properly stored and retrieved
   3. API responds within 200ms for basic operations

Do you approve this output?
> accept
```

## Human Feedback Options

### Accept
```
> accept
```
Moves to next checkpoint

### Directional Feedback
```
> Please focus more on mobile platform support
> The KPIs should include user engagement metrics
```
AI agents incorporate your direction in next iteration

### Force Exact Changes (NO_AI_CHANGE)
```
> NO_AI_CHANGE: "API must support offline mode with sync"
```
Content in quotes included exactly as written

## File Structure

After running:
```
outputs/
├── intents/
│   └── v1.json                 # Your intent specification
├── business_scope_kpi/
│   └── v1.json                 # Business definition
└── chat_history/
    └── business_scope_kpi_v1_*.json  # Agent conversation log
```

## Tips

### 💡 For Best Results

1. **Be specific** in your initial intent description
2. **Iterate** - Don't expect perfection first try
3. **Use NO_AI_CHANGE** only when you need exact wording
4. **Trust the agents** - They're designed to keep things lean
5. **Review carefully** - You have final say on all outputs

### ⚡ Quick Commands

```bash
# Run pipeline
python pipeline.py

# Test without API calls
python test.py

# See example usage
python examples.py
```

## Troubleshooting

### OpenAI API errors?
- Check your API key in `config.py`
- Verify you have credits at platform.openai.com
- Try a different model (gpt-4o-mini is cheaper)

### Pipeline not finding previous versions?
- Check `outputs/` directory exists
- Verify JSON files are properly formatted

### Agents not collaborating well?
- Increase `max_agent_turns` in config.py
- Try different `discussion_mode` (sequential vs parallel)
- Adjust AI_TEMPERATURE for more/less creativity

## Next Steps

Once you complete checkpoints 0 and 1, you'll have:
- ✅ Clear intent specification
- ✅ Lean business objective
- ✅ Defined scope boundaries
- ✅ Measurable KPIs

Future checkpoints will build on this foundation to create:
- Technical architecture
- User stories
- API specifications
- And more!

## Need Help?

- See `MODULAR_PIPELINE_GUIDE.md` for detailed documentation
- Check `config.py` for all configuration options
- Review `OPENAI_SETUP.md` for API setup help

Happy building! 🚀
