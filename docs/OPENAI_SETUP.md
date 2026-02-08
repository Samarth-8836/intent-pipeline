# OpenAI Configuration Guide

## Quick Setup

### Step 1: Get Your OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Navigate to **API Keys** section
4. Click **Create new secret key**
5. Copy the key (you won't be able to see it again!)

### Step 2: Configure the Application

Open `config.py` and update these settings:

```python
# OpenAI Service Configuration
OPENAI_BASE_URL = "https://api.openai.com/v1"
OPENAI_API_KEY = "sk-proj-xxxxxxxxxxxxxxxxxxxxx"  # Paste your key here
OPENAI_MODEL = "gpt-4o"  # Choose your model
```

### Step 3: Run the Application

```bash
python main.py
```

---

## Model Selection

### Recommended Models

| Model | Best For | Cost | Speed |
|-------|----------|------|-------|
| `gpt-4o` | High quality, structured output | $$$ | Fast |
| `gpt-4o-mini` | Good balance of quality and cost | $$ | Very Fast |
| `gpt-4-turbo` | Complex reasoning | $$$ | Fast |
| `gpt-3.5-turbo` | Budget-friendly option | $ | Very Fast |

### Model Configuration

In `config.py`:

```python
# For highest quality
OPENAI_MODEL = "gpt-4o"

# For best value
OPENAI_MODEL = "gpt-4o-mini"

# For legacy compatibility
OPENAI_MODEL = "gpt-3.5-turbo"
```

---

## Alternative Providers

### Azure OpenAI

```python
OPENAI_BASE_URL = "https://YOUR-RESOURCE.openai.azure.com"
OPENAI_API_KEY = "your-azure-api-key"
OPENAI_MODEL = "gpt-4"  # Use your deployment name
```

### OpenRouter (Access Multiple Models)

```python
OPENAI_BASE_URL = "https://openrouter.ai/api/v1"
OPENAI_API_KEY = "sk-or-xxxxxxxxxxxxx"
OPENAI_MODEL = "openai/gpt-4o"  # Format: provider/model
```

Available models on OpenRouter:
- `openai/gpt-4o`
- `anthropic/claude-3.5-sonnet`
- `google/gemini-pro`
- `meta-llama/llama-3.1-70b-instruct`

### Local LLMs (LM Studio, Ollama, etc.)

```python
OPENAI_BASE_URL = "http://localhost:1234/v1"
OPENAI_API_KEY = "not-needed"  # Local models don't need keys
OPENAI_MODEL = "llama-3.1-8b"  # Your local model name
```

Popular local LLM tools:
- **LM Studio**: User-friendly GUI, OpenAI-compatible API
- **Ollama**: CLI-based, easy model management
- **vLLM**: High-performance inference server

---

## Environment Variables (Recommended)

For better security, use environment variables instead of hardcoding:

### Step 1: Create a `.env` file

```bash
# .env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
OPENAI_MODEL=gpt-4o
```

### Step 2: Install python-dotenv

```bash
pip install python-dotenv
```

### Step 3: Update `config.py`

```python
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_BASE_URL = "https://api.openai.com/v1"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your-api-key-here")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")
```

---

## Advanced Configuration

### Temperature Settings

Controls randomness in responses:

```python
AI_TEMPERATURE = 0.0  # Deterministic, consistent
AI_TEMPERATURE = 0.3  # Recommended for structured output
AI_TEMPERATURE = 0.7  # More creative
AI_TEMPERATURE = 1.0  # Maximum creativity
```

### Token Limits

```python
AI_MAX_TOKENS = 1000   # Shorter responses, lower cost
AI_MAX_TOKENS = 2000   # Default, good balance
AI_MAX_TOKENS = 4000   # Longer, detailed responses
```

---

## Cost Optimization

### Tips to Reduce Costs

1. **Use cheaper models**: `gpt-4o-mini` or `gpt-3.5-turbo`
2. **Lower max_tokens**: Set to minimum needed (1000-1500)
3. **Cache results**: Don't reprocess the same inputs
4. **Use local models**: Free, unlimited usage

### Cost Estimates (as of 2024)

| Model | Input Cost | Output Cost | Example Cost* |
|-------|-----------|-------------|---------------|
| gpt-4o | $2.50/1M tokens | $10.00/1M tokens | ~$0.01 |
| gpt-4o-mini | $0.15/1M tokens | $0.60/1M tokens | ~$0.001 |
| gpt-3.5-turbo | $0.50/1M tokens | $1.50/1M tokens | ~$0.002 |

*Per intent processing (approximate)

---

## Troubleshooting

### "Invalid API Key" Error

- Check that you copied the key correctly
- Ensure there are no extra spaces
- Verify the key hasn't been revoked
- Check you have credits in your OpenAI account

### "Model not found" Error

- Verify the model name is correct
- Check if you have access to that model
- Some models require specific account types

### "Rate limit exceeded" Error

- You're making requests too quickly
- Upgrade your OpenAI plan
- Add a delay between requests

### Connection Errors

- Check your internet connection
- Verify the base URL is correct
- Check if you need a proxy
- Ensure firewall isn't blocking the request

---

## Security Best Practices

1. **Never commit API keys** to version control
2. **Use environment variables** for sensitive data
3. **Rotate keys regularly** (every 90 days)
4. **Set spending limits** in OpenAI dashboard
5. **Use `.gitignore`** to exclude `.env` files

Example `.gitignore`:
```
.env
*.key
```

---

## Testing Your Configuration

Run the test script to verify everything is set up correctly:

```bash
python test.py
```

Or test the OpenAI connection directly:

```python
from ai_service import AIService

service = AIService()
result = service.process_intent(
    current_world_status="Test",
    desired_status="Test",
    constraints="None"
)
print(result)
```

---

## Getting Help

### OpenAI Resources
- [OpenAI Documentation](https://platform.openai.com/docs)
- [API Reference](https://platform.openai.com/docs/api-reference)
- [Community Forum](https://community.openai.com/)

### Common Issues
- Check OpenAI's status page if API is down
- Review error messages carefully
- Ensure billing is set up correctly
- Verify API key has necessary permissions
