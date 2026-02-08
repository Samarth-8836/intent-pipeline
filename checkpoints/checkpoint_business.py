"""
Business Scope & KPI Checkpoint
Defines business objectives, scope, and success metrics through agent collaboration.
"""

import json
from typing import Dict, Any
from checkpoints.base_checkpoint import BaseCheckpoint
from managers.checkpoint_output_manager import CheckpointOutputManager
from managers.chat_history_manager import ChatHistoryManager
from agents.meta_agent import MetaAgent
from agents.agent_orchestrator import AgentOrchestrator
from agents.moderator_agent import ModeratorAgent
import config


class CheckpointBusinessScopeKPI(BaseCheckpoint):
    """
    Checkpoint 1: Business Scope & KPIs
    Uses agent collaboration to define lean business objectives, scope, and KPIs.
    """
    
    def __init__(self):
        """Initialize the business scope & KPI checkpoint."""
        checkpoint_config = config.CHECKPOINT_CONFIGS["business_scope_kpi"]
        super().__init__("business_scope_kpi", checkpoint_config)
        
        self.output_manager = CheckpointOutputManager(
            config.OUTPUTS_DIRECTORY,
            checkpoint_config["output_directory"]
        )
        self.chat_manager = ChatHistoryManager(
            config.OUTPUTS_DIRECTORY,
            config.CHAT_HISTORY_DIRECTORY
        )
        
        # Initialize agent system
        self.meta_agent = MetaAgent()
        self.moderator = ModeratorAgent()
    
    def execute(self, input_data: Any, version: int) -> Dict[str, Any]:
        """
        Execute the business scope & KPI checkpoint.
        
        Args:
            input_data: Intent data from previous checkpoint
            version: Pipeline version number
            
        Returns:
            Structured output with objective, scope, and KPIs
        """
        print("\n" + "="*60)
        print(f"CHECKPOINT: {self.get_name()}")
        print(f"Description: {self.get_description()}")
        print("="*60 + "\n")
        
        # Check if already exists
        if self.output_manager.exists(version):
            print(f"📁 Output v{version} already exists. Loading...")
            existing = self.output_manager.load(version)
            self._display_output(existing, version)
            
            print("Do you want to recreate this? (y/n): ", end="")
            choice = input().strip().lower()
            if choice != 'y':
                return existing
            print()
        
        # Display input intent
        print("📄 Input Intent:")
        print(json.dumps(input_data, indent=2))
        print()
        
        # Run agent collaboration with human approval loop
        max_human_iterations = self.config.get("max_human_iterations", 3)
        iteration = 0
        approved = False
        human_feedback = ""
        
        while not approved and iteration < max_human_iterations:
            iteration += 1
            print(f"\n{'='*60}")
            print(f"Iteration {iteration}/{max_human_iterations}")
            print(f"{'='*60}\n")
            
            # Run agent collaboration
            output = self._run_agent_collaboration(
                input_data, version, human_feedback
            )
            
            # Display output to human
            self._display_output(output, version)
            
            # Get human approval
            approved, feedback = self._get_human_approval()
            
            if not approved:
                human_feedback = feedback
                print(f"\n💬 Human feedback received. Running next iteration...\n")
        
        if not approved:
            print(f"\n⚠️  Maximum iterations ({max_human_iterations}) reached.")
            print("Using last generated output.\n")
        
        # Save final output
        self.output_manager.save(output, version)
        print(f"✅ Business Scope & KPIs defined successfully!")
        
        return output
    
    def get_output_path(self, version: int) -> str:
        """Get the output file path."""
        return self.output_manager._get_filepath(version)
    
    def _run_agent_collaboration(
        self,
        input_data: Dict[str, Any],
        version: int,
        human_feedback: str = ""
    ) -> Dict[str, Any]:
        """
        Run the agent collaboration process.
        
        Args:
            input_data: Input data from previous checkpoint
            version: Pipeline version
            human_feedback: Optional human feedback from previous iteration
            
        Returns:
            Structured output dictionary
        """
        # Create chat session
        session_id = self.chat_manager.create_session(self.checkpoint_name, version)
        
        # Get conversation history (if any)
        conversation_history = self.chat_manager.get_conversation_context(session_id)
        
        # Step 1: Meta agent creates specialized agents
        print("🎭 Creating specialized agents...")
        try:
            agents = self.meta_agent.create_agents(
                self.checkpoint_name,
                self.config,
                input_data,
                conversation_history
            )
            print(f"   Created {len(agents)} agents:")
            for agent in agents:
                print(f"   - {agent['name']}: {agent['role']}")
            print()
        except Exception as e:
            print(f"   Error creating agents: {e}")
            print("   Using default agents as fallback")
            agents = self.meta_agent._get_default_agents(self.checkpoint_name, 
                                                         self.config.get("max_agents", 2))
            print(f"   Created {len(agents)} default agents")
            print()
        
        # Step 2: Run agent discussion
        discussion_mode = self.config.get("discussion_mode", "sequential")
        orchestrator = AgentOrchestrator(self.chat_manager)
        
        conversation = orchestrator.run_discussion(
            session_id,
            agents,
            input_data,
            self.config,
            mode=discussion_mode
        )
        
        # Step 3: Moderator synthesizes output
        print("⚖️  Moderator synthesizing final output...\n")
        try:
            output = self.moderator.synthesize(
                self.checkpoint_name,
                self.config,
                input_data,
                conversation,
                human_feedback
            )
            
            # Validate the output schema
            output = self._validate_output_schema(output)
            
        except Exception as e:
            print(f"   Error in synthesis: {e}")
            print("   Please try again or adjust configuration")
            raise
        
        # Optionally display agent conversation
        if self.config.get("show_agent_conversation", False):
            print("\n📜 Agent Conversation:")
            print("="*60)
            print(conversation)
            print("="*60 + "\n")
        
        return output
    
    def _validate_output_schema(self, output: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate the output matches the expected schema for this checkpoint.
        
        Args:
            output: Raw output from moderator
            
        Returns:
            Validated and possibly corrected output
        """
        # Required fields for business_scope_kpi
        if "objective" not in output:
            raise ValueError("Missing required field: 'objective'")
        
        # Ensure scope has correct structure
        if "scope" not in output:
            output["scope"] = {"in_scope": [], "out_of_scope": []}
        elif not isinstance(output["scope"], dict):
            output["scope"] = {"in_scope": [], "out_of_scope": []}
        else:
            if "in_scope" not in output["scope"]:
                output["scope"]["in_scope"] = []
            if "out_of_scope" not in output["scope"]:
                output["scope"]["out_of_scope"] = []
        
        # Ensure KPIs is a list
        if "kpis" not in output:
            output["kpis"] = []
        elif not isinstance(output["kpis"], list):
            output["kpis"] = [output["kpis"]]
        
        return output
    
    def _display_output(self, output: Dict[str, Any], version: int):
        """Display the output in a formatted way."""
        print("\n" + "="*60)
        print(f"BUSINESS SCOPE & KPIs v{version}")
        print("="*60 + "\n")
        
        print("🎯 BUSINESS OBJECTIVE:")
        print(f"   {output.get('objective', 'N/A')}\n")
        
        scope = output.get('scope', {})
        in_scope = scope.get('in_scope', [])
        out_of_scope = scope.get('out_of_scope', [])
        
        print("📦 SCOPE:")
        print("   In Scope:")
        if in_scope:
            for item in in_scope:
                print(f"   ✓ {item}")
        else:
            print("   (None defined)")
        
        print("\n   Out of Scope:")
        if out_of_scope:
            for item in out_of_scope:
                print(f"   ✗ {item}")
        else:
            print("   (None defined)")
        
        print("\n📊 KPIs:")
        kpis = output.get('kpis', [])
        if kpis:
            for i, kpi in enumerate(kpis, 1):
                print(f"   {i}. {kpi}")
        else:
            print("   (None defined)")
        
        print("\n" + "="*60 + "\n")
    
    def _get_human_approval(self) -> tuple[bool, str]:
        """
        Get human approval or feedback.
        
        Returns:
            Tuple of (approved, feedback)
        """
        print("Do you approve this output?")
        print("  • Type 'accept' to approve")
        print("  • Type 'NO_AI_CHANGE: \"your exact requirement\"' for non-negotiable changes")
        print("  • Or provide directional feedback for improvements")
        print("\nYour response: ", end="")
        
        response = input().strip()
        
        if response.lower() == 'accept':
            return True, ""
        else:
            return False, response
