"""
Pipeline Orchestrator
Main entry point for the modular pipeline system.
"""

import os
from typing import List
from checkpoints import CheckpointIntents, CheckpointBusinessScopeKPI
import config


class Pipeline:
    """
    Main pipeline orchestrator.
    Executes checkpoints in sequence, managing data flow between them.
    """
    
    def __init__(self):
        """Initialize the pipeline with all checkpoints."""
        self.checkpoints = self._initialize_checkpoints()
        self.version = None
    
    def _initialize_checkpoints(self) -> List:
        """
        Initialize checkpoint instances in execution order.
        
        Returns:
            List of checkpoint instances
        """
        checkpoint_map = {
            "intents": CheckpointIntents(),
            "business_scope_kpi": CheckpointBusinessScopeKPI(),
            # Future checkpoints will be added here
        }
        
        # Build checkpoint list in configured order
        checkpoints = []
        for checkpoint_name in config.PIPELINE_EXECUTION_ORDER:
            if checkpoint_name in checkpoint_map:
                checkpoint = checkpoint_map[checkpoint_name]
                if checkpoint.is_enabled():
                    checkpoints.append(checkpoint)
            else:
                print(f"⚠️  Warning: Checkpoint '{checkpoint_name}' not found")
        
        return checkpoints
    
    def run(self):
        """Execute the complete pipeline."""
        print("\n" + "="*70)
        print("PIPELINE EXECUTION")
        print("="*70)
        
        # Determine version
        self.version = self._get_pipeline_version()
        print(f"\n📌 Pipeline Version: v{self.version}")
        print(f"📋 Checkpoints to execute: {len(self.checkpoints)}")
        for i, cp in enumerate(self.checkpoints, 1):
            print(f"   {i}. {cp.get_name()}")
        print()
        
        # Execute checkpoints in sequence
        previous_output = None
        
        for i, checkpoint in enumerate(self.checkpoints, 1):
            print(f"\n{'='*70}")
            print(f"EXECUTING CHECKPOINT {i}/{len(self.checkpoints)}")
            print(f"{'='*70}")
            
            try:
                # Execute checkpoint with output from previous checkpoint as input
                output = checkpoint.execute(previous_output, self.version)
                previous_output = output
                
            except Exception as e:
                print(f"\n❌ Error in checkpoint '{checkpoint.get_name()}': {e}")
                print("Pipeline execution stopped.")
                return
        
        # Pipeline completed
        print("\n" + "="*70)
        print("✅ PIPELINE COMPLETED SUCCESSFULLY!")
        print("="*70 + "\n")
        
        self._display_summary()
    
    def _get_pipeline_version(self) -> int:
        """
        Determine the pipeline version.
        
        For the intents checkpoint, we check if it already has versions.
        If yes, we increment. If no, we start at 1.
        
        Returns:
            Version number to use
        """
        # Check the first checkpoint's output directory
        intents_checkpoint = self.checkpoints[0]
        output_path = intents_checkpoint.get_output_path(1)
        output_dir = os.path.dirname(output_path)
        
        if not os.path.exists(output_dir):
            return 1
        
        # Find highest version number
        files = [f for f in os.listdir(output_dir) if f.startswith("v") and f.endswith(".json")]
        
        if not files:
            return 1
        
        versions = []
        for f in files:
            try:
                version_str = f[1:-5]  # Remove 'v' and '.json'
                versions.append(int(version_str))
            except ValueError:
                continue
        
        if versions:
            latest = max(versions)
            
            # Ask user if they want to create a new version or modify existing
            print(f"\n📁 Found existing pipeline (latest: v{latest})")
            print("Options:")
            print("  1. Create new version (v" + str(latest + 1) + ")")
            print(f"  2. Modify existing version (v{latest})")
            print("\nYour choice (1/2): ", end="")
            
            choice = input().strip()
            
            if choice == "1":
                return latest + 1
            elif choice == "2":
                return latest
            else:
                print("Invalid choice. Creating new version.")
                return latest + 1
        
        return 1
    
    def _display_summary(self):
        """Display pipeline execution summary."""
        print(f"Pipeline v{self.version} Summary:")
        print(f"  • {len(self.checkpoints)} checkpoints executed")
        print(f"  • All outputs saved to: {config.OUTPUTS_DIRECTORY}")
        print()


def main():
    """Main entry point."""
    pipeline = Pipeline()
    pipeline.run()


if __name__ == "__main__":
    main()
