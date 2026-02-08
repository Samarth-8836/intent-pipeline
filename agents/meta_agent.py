"""
Meta Agent
Creates specialized agents based on task complexity and requirements.
"""

import json
from typing import List, Dict, Any
from ai_service import AIService
import config


class MetaAgent:
    """
    Meta agent that analyzes the task and creates specialized agents.
    """
    
    def __init__(self):
        """Initialize the meta agent."""
        self.ai_service = AIService()
    
    def create_agents(
        self,
        checkpoint_name: str,
        checkpoint_config: Dict[str, Any],
        input_data: Dict[str, Any],
        conversation_history: str = ""
    ) -> List[Dict[str, str]]:
        """
        Create specialized agents for the task.
        
        Args:
            checkpoint_name: Name of the checkpoint
            checkpoint_config: Configuration for this checkpoint
            input_data: Input data for the checkpoint
            conversation_history: Previous agent conversation (if any)
            
        Returns:
            List of agent specifications with name and system_prompt
        """
        max_agents = checkpoint_config.get("max_agents", 3)
        instructions = checkpoint_config.get("instructions", "")
        output_schema = checkpoint_config.get("output_schema", {})
        
        prompt = self._build_creation_prompt(
            checkpoint_name,
            input_data,
            output_schema,
            instructions,
            max_agents,
            conversation_history
        )
        
        try:
            response = self.ai_service._call_ai_api(prompt)
            agents_data = self.ai_service._parse_ai_response(response)
            
            # Validate and return agents
            if "agents" in agents_data and isinstance(agents_data["agents"], list):
                return agents_data["agents"][:max_agents]  # Ensure we don't exceed max
            else:
                print("Warning: AI response didn't contain 'agents' array. Using defaults.")
                return self._get_default_agents(checkpoint_name, max_agents)
                
        except Exception as e:
            print(f"Error creating agents: {e}")
            print("Using default agents as fallback.")
            return self._get_default_agents(checkpoint_name, max_agents)
    
    def _build_creation_prompt(
        self,
        checkpoint_name: str,
        input_data: Dict[str, Any],
        output_schema: Dict[str, Any],
        instructions: str,
        max_agents: int,
        conversation_history: str
    ) -> str:
        """Build the prompt for agent creation."""
        
        prompt = f"""You are a Meta Agent responsible for creating specialized agents to accomplish a task.

TASK: {checkpoint_name}

INPUT DATA:
{json.dumps(input_data, indent=2)}

REQUIRED OUTPUT SCHEMA:
{json.dumps(output_schema, indent=2)}

INSTRUCTIONS:
{instructions}

"""
        
        if conversation_history:
            prompt += f"""
PREVIOUS CONVERSATION:
{conversation_history}

The previous conversation shows that agents have already discussed this task.
Create agents that can build upon or improve this discussion.
"""
        else:
            prompt += """
This is the first iteration. Create agents with diverse perspectives to explore the problem thoroughly.
"""
        
        prompt += f"""
Create between 1 and {max_agents} specialized agents to accomplish this task.

Each agent should have:
1. A unique perspective or expertise
2. A clear role in achieving the goal
3. A focused system prompt that guides their thinking

IMPORTANT GUIDELINES:
- Agents should have diverse viewpoints to ensure comprehensive coverage
- Each agent should focus on different aspects (e.g., one on business viability, one on user needs, one on constraints)
- Agents should complement each other, not duplicate perspectives
- System prompts should be specific and actionable

Return your response as JSON in this exact format:

{{
  "agents": [
    {{
      "name": "Agent Name",
      "role": "Brief description of role",
      "system_prompt": "Detailed system prompt for this agent"
    }}
  ]
}}

Only return the JSON, no markdown formatting."""
        
        return prompt
    
    def _get_default_agents(self, checkpoint_name: str, max_agents: int) -> List[Dict[str, str]]:
        """
        Get default agents as fallback.
        
        Args:
            checkpoint_name: Name of checkpoint
            max_agents: Maximum number of agents
            
        Returns:
            List of default agent specifications
        """
        if checkpoint_name == "business_scope_kpi":
            agents = [
                {
                    "name": "Business Strategist",
                    "role": "Defines business objectives and strategic direction",
                    "system_prompt": "You are a Business Strategist. Focus on defining clear, measurable business objectives. Think about the core business problem being solved and the value being created. Keep objectives lean and focused on pre-MVP essentials."
                },
                {
                    "name": "Scope Architect",
                    "role": "Defines clear boundaries of what's in and out of scope",
                    "system_prompt": "You are a Scope Architect. Your job is to clearly define what is included and excluded from the project. Focus on the minimum viable scope needed to prove the concept works. Be ruthlessly pragmatic about what's essential vs. nice-to-have."
                }
            ]
        else:
            # Generic default agents
            agents = [
                {
                    "name": "Analyst",
                    "role": "Analyzes requirements and identifies key points",
                    "system_prompt": "You are an Analyst. Break down the problem systematically and identify key requirements and considerations."
                },
                {
                    "name": "Synthesizer",
                    "role": "Combines insights into coherent output",
                    "system_prompt": "You are a Synthesizer. Take various perspectives and combine them into a clear, actionable output."
                }
            ]
        
        return agents[:max_agents]
