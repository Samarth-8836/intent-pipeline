"""
Intent Manager Module
Handles intent versioning, storage, and retrieval.
"""

import json
import os
from typing import Dict, Optional, Tuple


class IntentManager:
    """Manages intent versions and file storage."""
    
    def __init__(self, intents_dir: str = "./intents"):
        """
        Initialize the intent manager.
        
        Args:
            intents_dir: Directory where intent files are stored
        """
        self.intents_dir = intents_dir
        self._ensure_intents_directory()
    
    def _ensure_intents_directory(self):
        """Create the intents directory if it doesn't exist."""
        if not os.path.exists(self.intents_dir):
            os.makedirs(self.intents_dir)
            print(f"Created intents directory: {self.intents_dir}")
    
    def get_latest_version(self) -> int:
        """
        Get the latest intent version number.
        
        Returns:
            The latest version number (0 if no intents exist)
        """
        if not os.path.exists(self.intents_dir):
            return 0
        
        # List all intent files
        intent_files = [
            f for f in os.listdir(self.intents_dir) 
            if f.startswith("v") and f.endswith(".json")
        ]
        
        if not intent_files:
            return 0
        
        # Extract version numbers
        versions = []
        for filename in intent_files:
            try:
                # Extract number from "v1.json", "v2.json", etc.
                version_str = filename[1:-5]  # Remove 'v' and '.json'
                versions.append(int(version_str))
            except ValueError:
                continue
        
        return max(versions) if versions else 0
    
    def get_next_version(self) -> int:
        """
        Get the next version number.
        
        Returns:
            The next version number to use
        """
        return self.get_latest_version() + 1
    
    def load_intent(self, version: int) -> Optional[Dict]:
        """
        Load an intent from file.
        
        Args:
            version: The version number to load
            
        Returns:
            The intent dictionary, or None if not found
        """
        filepath = self._get_filepath(version)
        
        if not os.path.exists(filepath):
            return None
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading intent v{version}: {e}")
            return None
    
    def get_latest_intent(self) -> Optional[Dict]:
        """
        Get the latest intent.
        
        Returns:
            The latest intent dictionary, or None if no intents exist
        """
        latest_version = self.get_latest_version()
        if latest_version == 0:
            return None
        return self.load_intent(latest_version)
    
    def save_intent(self, intent: Dict, version: Optional[int] = None) -> Tuple[str, int]:
        """
        Save an intent to file.
        
        Args:
            intent: The intent dictionary to save
            version: The version number (auto-increments if None)
            
        Returns:
            Tuple of (filepath, version_number)
        """
        if version is None:
            version = self.get_next_version()
        
        filepath = self._get_filepath(version)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(intent, f, indent=2, ensure_ascii=False)
            
            print(f"✓ Intent saved to: {filepath}")
            return filepath, version
            
        except Exception as e:
            print(f"Error saving intent: {e}")
            raise
    
    def _get_filepath(self, version: int) -> str:
        """
        Get the filepath for a given version.
        
        Args:
            version: The version number
            
        Returns:
            The full filepath
        """
        return os.path.join(self.intents_dir, f"v{version}.json")
    
    def has_previous_intents(self) -> bool:
        """
        Check if there are any previous intents.
        
        Returns:
            True if previous intents exist, False otherwise
        """
        return self.get_latest_version() > 0
    
    def display_intent_summary(self, intent: Dict, version: int):
        """
        Display a formatted summary of an intent.
        
        Args:
            intent: The intent dictionary
            version: The version number
        """
        print("\n" + "="*60)
        print(f"INTENT v{version} SUMMARY")
        print("="*60)
        print(f"\n📋 Desired State:")
        print(f"   {intent.get('desired_state', 'N/A')}")
        print(f"\n📍 Current State:")
        print(f"   {intent.get('current_state', 'N/A')}")
        print(f"\n💡 Change Reason:")
        print(f"   {intent.get('change_reason', 'N/A')}")
        
        constraints = intent.get('constraints', [])
        if constraints:
            print(f"\n⚙️  Constraints:")
            for constraint in constraints:
                print(f"   • {constraint}")
        else:
            print(f"\n⚙️  Constraints: None")
        
        print("\n" + "="*60 + "\n")
