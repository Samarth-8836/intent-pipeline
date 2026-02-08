"""
Intents Checkpoint
Captures and structures project requirements from user input.
"""

import os
from typing import Dict, Any, Tuple
from checkpoints.base_checkpoint import BaseCheckpoint
from managers.checkpoint_output_manager import CheckpointOutputManager
from ai_service import AIService
import config


class CheckpointIntents(BaseCheckpoint):
    """
    Checkpoint 0: Intent Specification
    Collects user inputs and converts them into structured intent JSON.
    """
    
    def __init__(self):
        """Initialize the intents checkpoint."""
        checkpoint_config = config.CHECKPOINT_CONFIGS["intents"]
        super().__init__("intents", checkpoint_config)
        
        self.ai_service = AIService()
        self.output_manager = CheckpointOutputManager(
            config.OUTPUTS_DIRECTORY,
            checkpoint_config["output_directory"]
        )
    
    def execute(self, input_data: Any, version: int) -> Dict[str, Any]:
        """
        Execute the intents checkpoint.
        
        Args:
            input_data: Not used for intents (user provides input directly)
            version: Pipeline version number
            
        Returns:
            Structured intent dictionary
        """
        print("\n" + "="*60)
        print(f"CHECKPOINT: {self.get_name()}")
        print("="*60 + "\n")
        
        # Check if this version already exists
        if self.output_manager.exists(version):
            print(f"📁 Intent v{version} already exists. Loading...")
            existing = self.output_manager.load(version)
            self.output_manager.display(existing, version)
            
            print("Do you want to recreate this intent? (y/n): ", end="")
            choice = input().strip().lower()
            if choice != 'y':
                return existing
            print()
        
        # Determine if modification or greenfield
        is_modification = version > 1
        previous_intent = None
        
        if is_modification:
            previous_intent = self.output_manager.load(version - 1)
            if previous_intent:
                print(f"📁 Building on previous intent (v{version - 1})")
                print(f"   Previous: {previous_intent.get('desired_state', 'Unknown')}\n")
        else:
            print("🆕 Creating new greenfield intent\n")
        
        # Collect user inputs
        inputs = self._collect_user_inputs()
        
        # Process with AI
        print("\n🤖 Processing inputs with AI...")
        try:
            intent = self.ai_service.process_intent(
                current_world_status=inputs[0],
                desired_status=inputs[1],
                constraints=inputs[2],
                previous_intent=previous_intent
            )
        except Exception as e:
            print(f"\n❌ Error processing intent: {e}")
            raise
        
        # Save the intent
        self.output_manager.save(intent, version)
        self.output_manager.display(intent, version)
        
        return intent
    
    def get_output_path(self, version: int) -> str:
        """Get the output file path."""
        return self.output_manager._get_filepath(version)
    
    def _collect_user_inputs(self) -> Tuple[str, str, str]:
        """
        Collect the three required inputs from the user.
        
        Returns:
            Tuple of (current_world_status, desired_status, constraints)
        """
        print("Please answer the following questions:\n")
        
        # Question 1
        print("1️⃣  What is the current world status?")
        print("    (Describe the current situation or problem)")
        current_world_status = input("    > ").strip()
        
        while not current_world_status:
            print("    ⚠️  This field is required. Please provide an answer.")
            current_world_status = input("    > ").strip()
        
        print()
        
        # Question 2
        print("2️⃣  What is the desired status?")
        print("    (Describe what you want to achieve)")
        desired_status = input("    > ").strip()
        
        while not desired_status:
            print("    ⚠️  This field is required. Please provide an answer.")
            desired_status = input("    > ").strip()
        
        print()
        
        # Question 3
        print("3️⃣  Any constraints?")
        print("    (Budget, technology, timeline, etc. - leave blank if none)")
        constraints = input("    > ").strip()
        
        return current_world_status, desired_status, constraints
