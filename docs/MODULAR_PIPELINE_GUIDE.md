# Modular Pipeline System - Documentation

## Overview

The Intent Pipeline has been refactored into a **modular, extensible checkpoint system** that makes it easy to add, remove, or modify pipeline stages. Each checkpoint is self-contained and follows a consistent interface.

## Architecture

### Directory Structure

```
intent-pipeline/
│
├── pipeline.py                    # Main orchestrator - RUN THIS!
├── config.py                      # All configurations
├── ai_service.py                  # OpenAI integration
│
├── checkpoints/                   # Pipeline stages
│   ├── __init__.py
│   ├── base_checkpoint.py        # Abstract base class
│   ├── checkpoint_intents.py     # Checkpoint 0: Intents
│   ├── checkpoint_business.py    # Checkpoint 1: Business Scope & KPIs
│   └── ...future checkpoints...
│
├── agents/                        # Agent collaboration system
│   ├── __init__.py
│   ├── meta_agent.py             # Creates specialized agents
│   ├── agent_orchestrator.py    # Manages agent discussions
│   └── moderator_agent.py        # Synthesizes outputs
│
├── managers/                      # Data and state management
│   ├── __init__.py
│   ├── intent_manager.py         # (Legacy) Intent management
│   ├── checkpoint_output_manager.py  # Generic output manager
│   └── chat_history_manager.py   # Conversation logging
│
└── outputs/                       # Generated outputs (auto-created)
    ├── intents/                  # Intent specifications
    │   ├── v1.json
    │   └── v2.json
    ├── business_scope_kpi/       # Business definitions
    │   ├── v1.json
    │   └── v2.json
    └── chat_history/             # Agent conversation logs
        └── *.json
```

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure OpenAI
# Edit config.py and add your API key

# 3. Run the pipeline
python pipeline.py
```

## How It Works

### Pipeline Execution Flow

1. **Version Determination**: Pipeline asks if you want to create new version or modify existing
2. **Sequential Execution**: Each checkpoint runs in order, passing output to the next
3. **Agent Collaboration** (for checkpoints that require it):
   - Meta-agent creates specialized agents based on task complexity
   - Agents discuss and collaborate (sequential or parallel mode)
   - Moderator synthesizes final output
4. **Human Approval** (for checkpoints that require it):
   - Human reviews output
   - Can accept or provide feedback
   - Process iterates until approved
5. **Output Storage**: All outputs saved with version control

### Example Pipeline Run

```
Pipeline v1:

Checkpoint 0: Intents
  → Collects user inputs (current state, desired state, constraints)
  → Processes with AI into structured JSON
  → Saves to outputs/intents/v1.json

Checkpoint 1: Business Scope & KPIs
  → Reads outputs/intents/v1.json as input
  → Meta-agent creates specialized agents
  → Agents collaborate to define:
      - Business Objective
      - Scope (in/out)
      - KPIs
  → Moderator synthesizes output
  → Human reviews and approves
  → Saves to outputs/business_scope_kpi/v1.json
```

## Checkpoints

### Checkpoint 0: Intents

**Purpose**: Capture and structure project requirements

**Input**: User provides answers to 3 questions
- What is the current world status?
- What is the desired status?
- Any constraints?

**Output**: Structured JSON
```json
{
  "desired_state": "...",
  "current_state": "...",
  "change_reason": "...",
  "constraints": ["..."]
}
```

**Requires Agents**: No  
**Requires Human Approval**: No

### Checkpoint 1: Business Scope & KPIs

**Purpose**: Define lean business objectives, scope, and success metrics

**Input**: Intent from Checkpoint 0

**Output**: Structured JSON
```json
{
  "objective": "Clear business objective statement",
  "scope": {
    "in_scope": ["What's included"],
    "out_of_scope": ["What's excluded"]
  },
  "kpis": ["Measurable success metrics"]
}
```

**Requires Agents**: Yes (2 agents, sequential discussion)  
**Requires Human Approval**: Yes (max 3 iterations)

**Agent Collaboration Process**:
1. Meta-agent creates 2 specialized agents (e.g., Business Strategist, Scope Architect)
2. Agents discuss for up to 5 turns (configurable)
3. Moderator synthesizes into final output
4. Human reviews:
   - Can accept (type "accept")
   - Can provide directional feedback
   - Can use `NO_AI_CHANGE: "exact requirement"` for non-negotiable items
5. If not accepted, process repeats with human feedback incorporated

## Agent System

### Meta Agent

**Role**: Creates specialized agents based on task complexity

**How it works**:
- Analyzes the input data and task requirements
- Determines how many agents are needed (up to configured max)
- Defines unique perspectives for each agent
- Creates system prompts that guide agent behavior

**Example**: For business scope, might create:
- Business Strategist (focuses on objectives)
- Scope Architect (defines boundaries)
- Metrics Expert (defines KPIs)

### Agent Orchestrator

**Role**: Manages discussions between agents

**Discussion Modes**:

**Sequential** (default for business_scope_kpi):
- Agents speak one after another
- Each agent builds on previous contributions
- Turn 1: Agent A → Agent B
- Turn 2: Agent A (sees B's input) → Agent B (sees A's new input)

**Parallel**:
- All agents see same context
- Agents respond independently
- Useful for divergent thinking

### Moderator Agent

**Role**: Synthesizes agent discussion into structured output

**Process**:
1. Reviews full conversation history
2. Identifies consensus points
3. Resolves conflicts
4. Ensures output matches required schema
5. Incorporates human feedback if provided

**NO_AI_CHANGE Handling**:
- Detects `NO_AI_CHANGE: "content"` in human feedback
- Extracts exact requirements
- Includes them unchanged in final output

## Configuration

All settings in `config.py`:

```python
CHECKPOINT_CONFIGS = {
    "business_scope_kpi": {
        "enabled": True,
        "max_agents": 2,              # Max concurrent agents
        "discussion_mode": "sequential",  # or "parallel"
        "max_agent_turns": 5,         # Conversation rounds
        "max_human_iterations": 3,    # Max human feedback cycles
        "show_agent_conversation": False,  # Show to human?
        "output_schema": {...},       # Expected output structure
        "instructions": "..."         # Task-specific guidance
    }
}

PIPELINE_EXECUTION_ORDER = [
    "intents",
    "business_scope_kpi",
    # Add future checkpoints here
]
```

## Adding New Checkpoints

### Step 1: Create Checkpoint Class

```python
# checkpoints/checkpoint_myfeature.py
from checkpoints.base_checkpoint import BaseCheckpoint
from managers.checkpoint_output_manager import CheckpointOutputManager
import config

class CheckpointMyFeature(BaseCheckpoint):
    def __init__(self):
        checkpoint_config = config.CHECKPOINT_CONFIGS["myfeature"]
        super().__init__("myfeature", checkpoint_config)
        
        self.output_manager = CheckpointOutputManager(
            config.OUTPUTS_DIRECTORY,
            checkpoint_config["output_directory"]
        )
    
    def execute(self, input_data, version):
        # Your checkpoint logic here
        output = {"result": "..."}
        self.output_manager.save(output, version)
        return output
    
    def get_output_path(self, version):
        return self.output_manager._get_filepath(version)
```

### Step 2: Add Configuration

```python
# config.py
CHECKPOINT_CONFIGS = {
    # ... existing checkpoints ...
    
    "myfeature": {
        "enabled": True,
        "name": "My Feature",
        "description": "What this checkpoint does",
        "requires_agents": True,  # If using agents
        "requires_human_approval": True,  # If needs approval
        "max_agents": 3,
        "discussion_mode": "parallel",
        "output_directory": "myfeature",
        # ... other settings ...
    }
}

PIPELINE_EXECUTION_ORDER = [
    "intents",
    "business_scope_kpi",
    "myfeature",  # Add here
]
```

### Step 3: Register Checkpoint

```python
# checkpoints/__init__.py
from .checkpoint_myfeature import CheckpointMyFeature

# pipeline.py
def _initialize_checkpoints(self):
    checkpoint_map = {
        "intents": CheckpointIntents(),
        "business_scope_kpi": CheckpointBusinessScopeKPI(),
        "myfeature": CheckpointMyFeature(),  # Add here
    }
    # ...
```

That's it! The checkpoint will now run in the pipeline.

## Features

### ✅ Modular Design
- Each checkpoint is self-contained
- Easy to add/remove/modify checkpoints
- Clear interfaces and abstractions

### ✅ Agent Collaboration
- Dynamic agent creation based on task
- Sequential or parallel discussion modes
- Configurable conversation depth

### ✅ Human-in-the-Loop
- Review and approve outputs
- Provide directional feedback
- Force specific requirements with NO_AI_CHANGE

### ✅ Version Control
- All outputs versioned (v1, v2, v3...)
- Can modify existing or create new versions
- Chat history logged for each session

### ✅ Extensible
- Add new checkpoints without changing core
- Configure agent behavior per checkpoint
- Customize output schemas

## Best Practices

### For Checkpoint Design

1. **Single Responsibility**: Each checkpoint should do one thing well
2. **Clear Inputs/Outputs**: Define explicit schemas
3. **Fail Gracefully**: Handle errors and provide helpful messages
4. **Configuration Over Code**: Use config.py for customization

### For Agent Collaboration

1. **Diverse Perspectives**: Ensure agents have unique viewpoints
2. **Focused Prompts**: Give agents clear, specific roles
3. **Iterative Refinement**: Use multiple turns to converge on quality
4. **Human Oversight**: Allow human review for critical decisions

### For Human Feedback

1. **Be Specific**: Clear feedback leads to better results
2. **Use NO_AI_CHANGE**: When you need exact wording preserved
3. **Iterate**: Don't expect perfection on first attempt
4. **Accept When Good Enough**: Avoid over-optimization

## Troubleshooting

### "Module not found" errors
```bash
# Ensure you're in the right directory
cd intent-pipeline
python pipeline.py
```

### Agents not creating properly
- Check OpenAI API key is configured
- Verify model has access (gpt-4o vs gpt-3.5-turbo)
- Review error messages in console

### Human approval loop not working
- Check that `requires_human_approval` is True in config
- Verify checkpoint inherits from BaseCheckpoint
- Review `_get_human_approval()` implementation

### Outputs not saving
- Check OUTPUTS_DIRECTORY exists and is writable
- Verify output_directory is configured for checkpoint
- Review logs for specific error messages

## Advanced Usage

### Running Specific Checkpoints

Currently, the pipeline always runs all checkpoints from start. To skip early checkpoints:

1. Ensure required input files exist (e.g., intents/v1.json)
2. Comment out checkpoint in PIPELINE_EXECUTION_ORDER
3. Update the checkpoint to load required inputs

### Custom Agent Creation Logic

Override `create_agents()` in Meta Agent to implement custom logic:

```python
class CustomMetaAgent(MetaAgent):
    def create_agents(self, checkpoint_name, ...):
        if checkpoint_name == "complex_task":
            return self._create_complex_agents(...)
        return super().create_agents(...)
```

### Chat History Analysis

```python
from managers.chat_history_manager import ChatHistoryManager

manager = ChatHistoryManager("./outputs", "chat_history")
manager.display_session("business_scope_kpi_v1_20260207_123456")
```

## Next Steps

This modular system is designed to scale. Future checkpoints might include:

- **Technical Architecture**: System design and technology choices
- **User Stories**: Feature breakdown and acceptance criteria
- **API Design**: Endpoint specifications and data models
- **Database Schema**: Data structure and relationships
- **Test Strategy**: Testing approach and coverage
- **Deployment Plan**: Rollout strategy and monitoring

Each checkpoint can be added independently without modifying existing ones!
