"""
Base Checkpoint Class
Abstract base class that all checkpoints must inherit from.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import os


class BaseCheckpoint(ABC):
    """
    Abstract base class for all pipeline checkpoints.
    
    Each checkpoint represents a stage in the pipeline that:
    1. Takes input (from previous checkpoint or user)
    2. Processes it (with or without agents)
    3. Produces structured output
    4. Optionally requires human approval
    """
    
    def __init__(self, checkpoint_name: str, config: Dict[str, Any]):
        """
        Initialize checkpoint.
        
        Args:
            checkpoint_name: Name of this checkpoint (e.g., "intents", "business_scope_kpi")
            config: Configuration dictionary for this checkpoint
        """
        self.checkpoint_name = checkpoint_name
        self.config = config
        self.enabled = config.get("enabled", True)
        
    @abstractmethod
    def execute(self, input_data: Any, version: int) -> Dict[str, Any]:
        """
        Execute the checkpoint logic.
        
        Args:
            input_data: Input data from previous checkpoint
            version: Current pipeline version number
            
        Returns:
            Dictionary containing the checkpoint output
        """
        pass
    
    @abstractmethod
    def get_output_path(self, version: int) -> str:
        """
        Get the output file path for this checkpoint.
        
        Args:
            version: Current pipeline version number
            
        Returns:
            Full path to output file
        """
        pass
    
    def is_enabled(self) -> bool:
        """Check if this checkpoint is enabled."""
        return self.enabled
    
    def requires_agents(self) -> bool:
        """Check if this checkpoint requires agent collaboration."""
        return self.config.get("requires_agents", False)
    
    def requires_human_approval(self) -> bool:
        """Check if this checkpoint requires human approval."""
        return self.config.get("requires_human_approval", False)
    
    def get_name(self) -> str:
        """Get the display name of this checkpoint."""
        return self.config.get("name", self.checkpoint_name)
    
    def get_description(self) -> str:
        """Get the description of this checkpoint."""
        return self.config.get("description", "")
