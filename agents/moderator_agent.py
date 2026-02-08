"""
Moderator Agent
Synthesizes agent discussions into final structured output.
"""

import json
from typing import Dict, Any
from ai_service import AIService


class ModeratorAgent:
    """
    Moderator that consolidates agent discussions into final output.
    """
    
    def __init__(self):
        """Initialize the moderator agent."""
        self.ai_service = AIService()
    
    def synthesize(
        self,
        checkpoint_name: str,
        checkpoint_config: Dict[str, Any],
        input_data: Dict[str, Any],
        conversation_history: str,
        human_feedback: str = ""
    ) -> Dict[str, Any]:
        """
        Synthesize agent discussion into final output.
        
        Args:
            checkpoint_name: Name of checkpoint
            checkpoint_config: Checkpoint configuration
            input_data: Original input data
            conversation_history: Full agent conversation
            human_feedback: Optional human feedback to incorporate
            
        Returns:
            Structured output dictionary
        """
        output_schema = checkpoint_config.get("output_schema", {})
        instructions = checkpoint_config.get("instructions", "")
        
        prompt = self._build_synthesis_prompt(
            checkpoint_name,
            input_data,
            output_schema,
            instructions,
            conversation_history,
            human_feedback
        )
        
        try:
            response = self.ai_service._call_ai_api(prompt)
            result = self.ai_service._parse_ai_response(response)
            
            # Return the parsed result without validation
            # Validation should be done by the checkpoint that knows the expected schema
            return result
            
        except Exception as e:
            print(f"Error synthesizing output: {e}")
            raise
    
    def _build_synthesis_prompt(
        self,
        checkpoint_name: str,
        input_data: Dict[str, Any],
        output_schema: Dict[str, Any],
        instructions: str,
        conversation_history: str,
        human_feedback: str
    ) -> str:
        """Build the prompt for synthesis."""
        
        prompt = f"""You are a Moderator responsible for synthesizing a discussion into structured output.

TASK: {checkpoint_name}

INPUT DATA:
{json.dumps(input_data, indent=2)}

REQUIRED OUTPUT SCHEMA:
{json.dumps(output_schema, indent=2)}

INSTRUCTIONS:
{instructions}

AGENT DISCUSSION:
{conversation_history}

"""
        
        if human_feedback:
            # Check for NO_AI_CHANGE directive
            if "NO_AI_CHANGE:" in human_feedback:
                prompt += f"""
CRITICAL HUMAN DIRECTIVE:
{human_feedback}

IMPORTANT: The human has provided explicit requirements marked with NO_AI_CHANGE.
Extract the content within quotes after NO_AI_CHANGE and include it EXACTLY as specified.
Do not modify or paraphrase content within NO_AI_CHANGE directives.
You may adjust surrounding content to ensure coherence, but the NO_AI_CHANGE content must remain unchanged.
"""
            else:
                prompt += f"""
HUMAN FEEDBACK:
{human_feedback}

The human has provided directional feedback. Use this as guidance to improve the output.
The feedback may not be comprehensive - use your judgment to interpret the intent and direction.
"""
        
        prompt += """
Your task is to synthesize the agent discussion and create the final output.

SYNTHESIS GUIDELINES:
1. Review all agent perspectives and identify consensus points
2. Resolve any conflicting viewpoints by finding balanced solutions
3. Ensure the output is lean but comprehensive - nothing critical missing, nothing unnecessary included
4. The output should be ready for implementation/execution
5. Follow the exact output schema provided

Return ONLY valid JSON matching the output schema. No markdown formatting."""
        
        return prompt
    
    def extract_no_change_directives(self, feedback: str) -> list:
        """
        Extract NO_AI_CHANGE directives from human feedback.
        
        Args:
            feedback: Human feedback text
            
        Returns:
            List of directives that must not be changed
        """
        directives = []
        
        if "NO_AI_CHANGE:" not in feedback:
            return directives
        
        # Simple extraction - look for content in quotes after NO_AI_CHANGE:
        parts = feedback.split("NO_AI_CHANGE:")
        for part in parts[1:]:  # Skip first part (before first NO_AI_CHANGE)
            # Find content in quotes
            if '"' in part:
                start = part.find('"') + 1
                end = part.find('"', start)
                if end > start:
                    directives.append(part[start:end])
        
        return directives
