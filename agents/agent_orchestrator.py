"""
Agent Orchestrator
Manages discussions between specialized agents.
"""

import json
from typing import List, Dict, Any
from ai_service import AIService
from managers.chat_history_manager import ChatHistoryManager


class AgentOrchestrator:
    """
    Orchestrates discussions between agents.
    Supports both sequential and parallel discussion modes.
    """
    
    def __init__(self, chat_manager: ChatHistoryManager):
        """
        Initialize the orchestrator.
        
        Args:
            chat_manager: Chat history manager instance
        """
        self.ai_service = AIService()
        self.chat_manager = chat_manager
    
    def run_discussion(
        self,
        session_id: str,
        agents: List[Dict[str, str]],
        input_data: Dict[str, Any],
        checkpoint_config: Dict[str, Any],
        mode: str = "sequential"
    ) -> str:
        """
        Run a discussion between agents.
        
        Args:
            session_id: Chat session ID
            agents: List of agent specifications
            input_data: Input data for discussion
            checkpoint_config: Checkpoint configuration
            mode: Discussion mode - "sequential" or "parallel"
            
        Returns:
            Full conversation history as string
        """
        max_turns = checkpoint_config.get("max_agent_turns", 5)
        
        if mode == "sequential":
            return self._run_sequential_discussion(
                session_id, agents, input_data, checkpoint_config, max_turns
            )
        elif mode == "parallel":
            return self._run_parallel_discussion(
                session_id, agents, input_data, checkpoint_config, max_turns
            )
        else:
            raise ValueError(f"Unknown discussion mode: {mode}")
    
    def _run_sequential_discussion(
        self,
        session_id: str,
        agents: List[Dict[str, str]],
        input_data: Dict[str, Any],
        checkpoint_config: Dict[str, Any],
        max_turns: int
    ) -> str:
        """
        Run sequential discussion where agents speak one after another.
        Stops early if agents converge on similar points.
        
        Each agent builds on previous agents' contributions.
        """
        print(f"\n🔄 Starting sequential discussion with {len(agents)} agents...")
        print(f"   (Up to {max_turns} turns, will stop early if consensus reached)\n")
        
        previous_messages = []  # Track messages to detect convergence
        
        for turn in range(max_turns):
            print(f"Turn {turn + 1}/{max_turns}")
            
            current_turn_messages = []
            
            for agent in agents:
                # Get conversation context so far
                context = self.chat_manager.get_conversation_context(session_id)
                
                # Agent makes their contribution
                message = self._get_agent_message(
                    agent, input_data, checkpoint_config, context
                )
                
                # Log the message
                self.chat_manager.add_message(
                    session_id,
                    role="agent",
                    content=message,
                    metadata={
                        "agent_name": agent["name"],
                        "turn": turn + 1
                    }
                )
                
                current_turn_messages.append(message)
                print(f"  ✓ {agent['name']} contributed")
            
            print()
            
            # Check for convergence after turn 2 (need at least 2 turns to compare)
            if turn >= 1:
                if self._check_convergence(previous_messages, current_turn_messages):
                    print(f"✓ Agents reached consensus after {turn + 1} turns\n")
                    break
            
            previous_messages = current_turn_messages
        
        return self.chat_manager.get_conversation_context(session_id)
    
    def _check_convergence(self, previous_messages: List[str], current_messages: List[str]) -> bool:
        """
        Check if agents have converged (repeating similar points).
        
        Simple heuristic: If current messages are very similar to previous messages,
        agents have likely reached consensus.
        
        Args:
            previous_messages: Messages from previous turn
            current_messages: Messages from current turn
            
        Returns:
            True if converged, False otherwise
        """
        if not previous_messages or not current_messages:
            return False
        
        # Simple similarity check: count common words
        # This is a basic heuristic - could be improved with semantic similarity
        def get_words(messages):
            return set(' '.join(messages).lower().split())
        
        prev_words = get_words(previous_messages)
        curr_words = get_words(current_messages)
        
        if len(prev_words) == 0 or len(curr_words) == 0:
            return False
        
        # Calculate Jaccard similarity
        intersection = len(prev_words & curr_words)
        union = len(prev_words | curr_words)
        similarity = intersection / union if union > 0 else 0
        
        # If similarity is very high (>0.75), agents are repeating themselves
        return similarity > 0.75
    
    def _run_parallel_discussion(
        self,
        session_id: str,
        agents: List[Dict[str, str]],
        input_data: Dict[str, Any],
        checkpoint_config: Dict[str, Any],
        max_turns: int
    ) -> str:
        """
        Run parallel discussion where all agents respond simultaneously.
        Stops early if agents converge.
        
        Agents see the same context and respond independently.
        """
        print(f"\n🔄 Starting parallel discussion with {len(agents)} agents...")
        print(f"   (Up to {max_turns} turns, will stop early if consensus reached)\n")
        
        previous_messages = []  # Track messages to detect convergence
        
        for turn in range(max_turns):
            print(f"Turn {turn + 1}/{max_turns}")
            
            # Get current context (same for all agents in parallel mode)
            context = self.chat_manager.get_conversation_context(session_id)
            
            current_turn_messages = []
            
            # All agents contribute in parallel (we simulate this sequentially but they see same context)
            for agent in agents:
                message = self._get_agent_message(
                    agent, input_data, checkpoint_config, context
                )
                
                self.chat_manager.add_message(
                    session_id,
                    role="agent",
                    content=message,
                    metadata={
                        "agent_name": agent["name"],
                        "turn": turn + 1
                    }
                )
                
                current_turn_messages.append(message)
                print(f"  ✓ {agent['name']} contributed")
            
            print()
            
            # Check for convergence after turn 2
            if turn >= 1:
                if self._check_convergence(previous_messages, current_turn_messages):
                    print(f"✓ Agents reached consensus after {turn + 1} turns\n")
                    break
            
            previous_messages = current_turn_messages
        
        return self.chat_manager.get_conversation_context(session_id)
    
    def _get_agent_message(
        self,
        agent: Dict[str, str],
        input_data: Dict[str, Any],
        checkpoint_config: Dict[str, Any],
        context: str
    ) -> str:
        """
        Get a message from an agent.
        
        Args:
            agent: Agent specification
            input_data: Input data
            checkpoint_config: Checkpoint configuration
            context: Current conversation context
            
        Returns:
            Agent's message
        """
        system_prompt = agent["system_prompt"]
        output_schema = checkpoint_config.get("output_schema", {})
        instructions = checkpoint_config.get("instructions", "")
        
        prompt = f"""INPUT DATA:
{json.dumps(input_data, indent=2)}

GOAL:
{instructions}

TARGET OUTPUT SCHEMA:
{json.dumps(output_schema, indent=2)}

"""
        
        if context:
            prompt += f"""CONVERSATION SO FAR:
{context}

Build upon this conversation. Add your unique perspective and insights.
"""
        else:
            prompt += """This is the start of the discussion. Share your initial thoughts and analysis.
"""
        
        prompt += f"""
As {agent['name']}, provide your perspective on how to define:
- Business Objective
- Scope (in-scope and out-of-scope)
- KPIs

Focus on your area of expertise. Be concise but thorough.
Keep the pre-MVP mindset - what's the absolute minimum needed to prove the concept?

Your response:"""
        
        try:
            # Create a temporary AI service instance with the agent's system prompt
            # We'll modify the API call to include the system prompt
            response = self._call_agent_api(system_prompt, prompt)
            return response
            
        except Exception as e:
            print(f"Error getting message from {agent['name']}: {e}")
            return f"[Error: Could not get response from {agent['name']}]"
    
    def _call_agent_api(self, system_prompt: str, user_prompt: str) -> str:
        """
        Call AI API with custom system prompt for agent.
        
        Args:
            system_prompt: Agent's system prompt
            user_prompt: User message
            
        Returns:
            AI response
        """
        import requests
        import config
        
        payload = {
            "model": config.OPENAI_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            "temperature": config.AI_TEMPERATURE,
            "max_tokens": config.AI_MAX_TOKENS
        }
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {config.OPENAI_API_KEY}"
        }
        
        endpoint = f"{config.OPENAI_BASE_URL.rstrip('/')}/chat/completions"
        
        response = requests.post(endpoint, json=payload, headers=headers, timeout=3000)
        response.raise_for_status()
        
        result = response.json()
        if 'choices' in result and len(result['choices']) > 0:
            return result['choices'][0]['message']['content']
        else:
            raise ValueError(f"Unexpected response format: {result}")
