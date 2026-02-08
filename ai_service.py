"""
AI Service Module
Handles all AI API interactions independently from the main application logic.
This allows easy swapping of AI providers without affecting the core application.

Now configured to use OpenAI API (or any OpenAI-compatible endpoint).
"""

import requests
import json
from typing import Dict, List, Optional
import config


class AIService:
    """Service for interacting with OpenAI API to process user inputs."""
    
    def __init__(self, base_url: str = None, api_key: str = None, model: str = None):
        """
        Initialize the AI service with OpenAI configuration.
        
        Args:
            base_url: The base URL for OpenAI API (uses config if not provided)
            api_key: The API key for authentication (uses config if not provided)
            model: The model to use (uses config if not provided)
        """
        self.base_url = base_url or config.OPENAI_BASE_URL
        self.api_key = api_key or config.OPENAI_API_KEY
        self.model = model or config.OPENAI_MODEL
        
        # Construct the full endpoint URL
        self.endpoint = f"{self.base_url.rstrip('/')}/chat/completions"
        
        # Validate configuration
        if self.api_key == "your-api-key-here":
            print("\n⚠️  WARNING: OpenAI API key not configured!")
            print("   Please set OPENAI_API_KEY in config.py\n")
    
    def process_intent(
        self,
        current_world_status: str,
        desired_status: str,
        constraints: str,
        previous_intent: Optional[Dict] = None
    ) -> Dict:
        """
        Process user inputs into a structured intent JSON using AI.
        
        Args:
            current_world_status: User's answer to "What is the current world status"
            desired_status: User's answer to "What is the desired status"
            constraints: User's answer to "Any constraints"
            previous_intent: The previous intent JSON if it exists
            
        Returns:
            Processed intent as a dictionary
        """
        prompt = self._build_prompt(
            current_world_status, 
            desired_status, 
            constraints, 
            previous_intent
        )
        
        response = self._call_ai_api(prompt)
        parsed = self._parse_ai_response(response)
        
        # Validate intent-specific schema
        return self._validate_intent_schema(parsed)
    
    def _build_prompt(
        self,
        current_world_status: str,
        desired_status: str,
        constraints: str,
        previous_intent: Optional[Dict]
    ) -> str:
        """Build the prompt for the AI API."""
        
        base_prompt = f"""You are an expert at analyzing project requirements and converting them into structured JSON specifications.

Given the following user inputs:

1. Current World Status: {current_world_status}
2. Desired Status: {desired_status}
3. Constraints: {constraints if constraints else "None"}

"""
        
        if previous_intent:
            base_prompt += f"""
This is a MODIFICATION to an existing project. The previous project state was:
- Desired State: {previous_intent.get('desired_state', 'Unknown')}
- Constraints: {', '.join(previous_intent.get('constraints', []))}

Use the previous project's desired_state as context for the current_state field.
Merge any new constraints with existing constraints.
"""
        else:
            base_prompt += """
This is a GREENFIELD project (new project from scratch).
The current_state should be "None" unless the user explicitly describes an existing system.
"""
        
        base_prompt += """
Convert these inputs into a JSON object with the following schema:

{
  "desired_state": "string (REQUIRED, 1-5000 characters) - A clear, concise description of what should be built/changed",
  "current_state": "string (REQUIRED, 1-5000 characters) - Either 'None' for greenfield OR a summary of the existing system state",
  "change_reason": "string (REQUIRED, 1-5000 characters) - Why this change is needed, based on the current world status",
  "constraints": ["array of strings (OPTIONAL) - Any technical, budget, or other constraints"]
}

IMPORTANT RULES:
1. For greenfield projects, current_state should be "None"
2. For modifications, current_state should reference the previous intent and summarize what exists
3. Extract change_reason from the "current world status" - it explains the problem/gap
4. Parse constraints carefully - look for budget, technology, timeline, etc.
5. Keep constraints as a list of clear, actionable items
6. Return ONLY valid JSON, no markdown, no explanations

JSON OUTPUT:
"""
        
        return base_prompt
    
    def _call_ai_api(self, prompt: str) -> str:
        """
        Make the actual API call to OpenAI.
        
        Args:
            prompt: The prompt to send to the AI
            
        Returns:
            The AI's response as a string
        """
        try:
            # Prepare the request payload in OpenAI's format
            payload = {
                "model": self.model,
                "messages": [
                    {
                        "role": "system",
                        "content": "You are an expert at analyzing project requirements and converting them into structured JSON specifications. Always return valid JSON without markdown formatting."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": config.AI_TEMPERATURE,
                "max_tokens": config.AI_MAX_TOKENS
            }
            
            # Prepare headers with authentication
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}"
            }
            
            # Make the API call
            response = requests.post(
                self.endpoint,
                json=payload,
                headers=headers,
                timeout=3000
            )
            
            response.raise_for_status()
            
            # Parse the OpenAI response
            result = response.json()
            
            # Extract the content from OpenAI's response format
            if 'choices' in result and len(result['choices']) > 0:
                return result['choices'][0]['message']['content']
            else:
                raise ValueError(f"Unexpected response format from OpenAI: {result}")
                
        except requests.exceptions.RequestException as e:
            print(f"Error calling OpenAI API: {e}")
            if hasattr(e, 'response') and e.response is not None:
                try:
                    error_detail = e.response.json()
                    print(f"Error details: {error_detail}")
                except:
                    print(f"Response text: {e.response.text}")
            raise
    
    def _parse_ai_response(self, response: str) -> Dict:
        """
        Parse the AI response into a structured dictionary.
        Does NOT validate specific fields - that's the caller's responsibility.
        
        Args:
            response: The raw AI response string
            
        Returns:
            Parsed dictionary (schema-agnostic)
        """
        try:
            # Try to extract JSON from the response
            # Sometimes AI returns markdown code blocks
            if "```json" in response:
                start = response.find("```json") + 7
                end = response.find("```", start)
                json_str = response[start:end].strip()
            elif "```" in response:
                start = response.find("```") + 3
                end = response.find("```", start)
                json_str = response[start:end].strip()
            else:
                json_str = response.strip()
            
            # Parse the JSON
            result = json.loads(json_str)
            
            return result
            
        except json.JSONDecodeError as e:
            print(f"Error parsing AI response as JSON: {e}")
            print(f"Response was: {response}")
            raise
        except Exception as e:
            print(f"Error processing AI response: {e}")
            raise
    
    def _validate_intent_schema(self, intent: Dict) -> Dict:
        """
        Validate and fix intent-specific schema.
        
        Args:
            intent: Parsed intent dictionary
            
        Returns:
            Validated intent dictionary
        """
        # Validate required fields for intents
        required_fields = ["desired_state", "current_state", "change_reason"]
        for field in required_fields:
            if field not in intent:
                raise ValueError(f"Missing required field: {field}")
        
        # Ensure constraints is a list
        if "constraints" not in intent:
            intent["constraints"] = []
        elif not isinstance(intent["constraints"], list):
            intent["constraints"] = [intent["constraints"]]
        
        return intent
