# Quick Start Guide

## 🚀 Get Started in 4 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure OpenAI (REQUIRED)

Edit `config.py` and add your API key:

```python
OPENAI_API_KEY = "sk-proj-xxxxxxxxxxxxxxxxxxxxx"  # Your key here
OPENAI_MODEL = "gpt-4o"  # Or gpt-4o-mini for lower cost
```

**Get an API key:** [platform.openai.com](https://platform.openai.com/)

**Detailed setup:** See [OPENAI_SETUP.md](OPENAI_SETUP.md)

### Step 3: Run the Pipeline
```bash
python main.py
```

### Step 4: Answer the Questions
The program will ask you:
1. **What is the current world status?** - Describe the problem or current situation
2. **What is the desired status?** - Describe what you want to achieve
3. **Any constraints?** - Budget, technology stack, timeline, etc.

That's it! Your intent will be processed and saved.

---

## 📋 What Gets Created?

After running, you'll have:
- `intents/v1.json` - Your first intent specification
- `intents/v2.json` - Second intent (if you run again)
- And so on...

---

## 🧪 Testing

Verify everything works without needing AI API access:
```bash
python test.py
```

---

## 📚 Examples

See programmatic usage examples:
```bash
python examples.py
```

---

## ⚙️ Configuration

Edit `config.py` to customize:
- AI API endpoint
- Intents storage directory
- AI model parameters

**Model Recommendations:**
- `gpt-4o` - Best quality (~$0.01 per intent)
- `gpt-4o-mini` - Best value (~$0.001 per intent)
- `gpt-3.5-turbo` - Budget option (~$0.002 per intent)

**See [OPENAI_SETUP.md](OPENAI_SETUP.md) for all configuration options**

---

## 🔄 Running Again

When you run the program again:
- **Greenfield**: It creates a new v1.json (if intents folder is empty)
- **Modification**: It creates v2.json, v3.json, etc. (builds on previous versions)

---

## 💡 Tips

1. **Be specific** in your answers for better AI processing
2. **List all constraints** upfront (budget, tech stack, timeline)
3. **Review the JSON** output to ensure accuracy
4. **Keep the intents folder** for version history

---

## 🆘 Troubleshooting

### OpenAI API not working?
1. Check your API key in `config.py`
2. Verify you have credits in your OpenAI account
3. Ensure internet connection is active
4. Try a different model (e.g., `gpt-4o-mini`)

### "Invalid API Key" error?
- Make sure you copied the entire key (starts with `sk-`)
- Check for extra spaces or quotes
- Verify key hasn't been revoked at platform.openai.com

### Can't find intents?
- Check the `intents/` directory in the same folder as main.py
- Or check the path in `config.py` → `INTENTS_DIRECTORY`

### Import errors?
```bash
pip install -r requirements.txt
```

---

## 📖 Full Documentation

See `README.md` for comprehensive documentation.

---

## 🎯 Your First Run

Example session:
```
1. Current world status: "Users struggle with managing tasks across multiple apps"
2. Desired status: "Build a unified task management API"
3. Constraints: "Budget: $5000, Use Python and FastAPI, Complete in 3 months"
```

Result: A structured JSON spec ready for development! 🎉
