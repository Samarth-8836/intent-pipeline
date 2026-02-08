"""
Checkpoint Output Manager
Handles reading and writing checkpoint outputs with version control.
"""

import json
import os
from typing import Dict, Any, Optional


class CheckpointOutputManager:
    """Manages checkpoint outputs with version control."""
    
    def __init__(self, base_directory: str, checkpoint_directory: str):
        """
        Initialize the output manager.
        
        Args:
            base_directory: Root directory for all outputs
            checkpoint_directory: Subdirectory for this checkpoint
        """
        self.base_directory = base_directory
        self.checkpoint_directory = checkpoint_directory
        self.full_path = os.path.join(base_directory, checkpoint_directory)
        self._ensure_directory()
    
    def _ensure_directory(self):
        """Create the checkpoint directory if it doesn't exist."""
        if not os.path.exists(self.full_path):
            os.makedirs(self.full_path)
            print(f"Created directory: {self.full_path}")
    
    def save(self, data: Dict[str, Any], version: int) -> str:
        """
        Save checkpoint output.
        
        Args:
            data: Dictionary to save
            version: Version number
            
        Returns:
            Path to saved file
        """
        filepath = self._get_filepath(version)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            print(f"✓ Saved to: {filepath}")
            return filepath
            
        except Exception as e:
            print(f"Error saving checkpoint output: {e}")
            raise
    
    def load(self, version: int) -> Optional[Dict[str, Any]]:
        """
        Load checkpoint output.
        
        Args:
            version: Version number to load
            
        Returns:
            Dictionary with checkpoint data, or None if not found
        """
        filepath = self._get_filepath(version)
        
        if not os.path.exists(filepath):
            return None
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading checkpoint output: {e}")
            return None
    
    def exists(self, version: int) -> bool:
        """
        Check if output exists for a version.
        
        Args:
            version: Version number
            
        Returns:
            True if file exists, False otherwise
        """
        return os.path.exists(self._get_filepath(version))
    
    def _get_filepath(self, version: int) -> str:
        """
        Get filepath for a version.
        
        Args:
            version: Version number
            
        Returns:
            Full filepath
        """
        return os.path.join(self.full_path, f"v{version}.json")
    
    def display(self, data: Dict[str, Any], version: int):
        """
        Display checkpoint output in a formatted way.
        
        Args:
            data: Checkpoint data
            version: Version number
        """
        print("\n" + "="*60)
        print(f"Checkpoint Output v{version}")
        print("="*60)
        print(json.dumps(data, indent=2))
        print("="*60 + "\n")
