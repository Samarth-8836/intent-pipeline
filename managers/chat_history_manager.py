"""
Chat History Manager
Manages conversation logs for agent discussions and human interactions.
"""

import json
import os
from typing import Dict, List, Any, Optional
from datetime import datetime


class ChatHistoryManager:
    """Manages chat history for checkpoint agent discussions."""
    
    def __init__(self, base_directory: str, chat_directory: str):
        """
        Initialize chat history manager.
        
        Args:
            base_directory: Root directory for all outputs
            chat_directory: Subdirectory for chat history
        """
        self.base_directory = base_directory
        self.chat_directory = chat_directory
        self.full_path = os.path.join(base_directory, chat_directory)
        self._ensure_directory()
    
    def _ensure_directory(self):
        """Create the chat history directory if it doesn't exist."""
        if not os.path.exists(self.full_path):
            os.makedirs(self.full_path)
    
    def create_session(self, checkpoint_name: str, version: int) -> str:
        """
        Create a new chat session.
        
        Args:
            checkpoint_name: Name of the checkpoint
            version: Pipeline version
            
        Returns:
            Session ID
        """
        session_id = f"{checkpoint_name}_v{version}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        filepath = self._get_filepath(session_id)
        
        initial_data = {
            "session_id": session_id,
            "checkpoint": checkpoint_name,
            "version": version,
            "created_at": datetime.now().isoformat(),
            "messages": []
        }
        
        self._save(session_id, initial_data)
        return session_id
    
    def add_message(
        self, 
        session_id: str, 
        role: str, 
        content: str, 
        metadata: Optional[Dict] = None
    ):
        """
        Add a message to the chat history.
        
        Args:
            session_id: Session identifier
            role: Message role (e.g., "system", "agent", "human", "moderator")
            content: Message content
            metadata: Optional metadata (agent name, turn number, etc.)
        """
        data = self._load(session_id)
        if data is None:
            raise ValueError(f"Session {session_id} not found")
        
        message = {
            "timestamp": datetime.now().isoformat(),
            "role": role,
            "content": content,
            "metadata": metadata or {}
        }
        
        data["messages"].append(message)
        self._save(session_id, data)
    
    def get_messages(self, session_id: str, role: Optional[str] = None) -> List[Dict]:
        """
        Get messages from a session.
        
        Args:
            session_id: Session identifier
            role: Optional filter by role
            
        Returns:
            List of messages
        """
        data = self._load(session_id)
        if data is None:
            return []
        
        messages = data.get("messages", [])
        
        if role:
            messages = [m for m in messages if m.get("role") == role]
        
        return messages
    
    def get_conversation_context(self, session_id: str) -> str:
        """
        Get the full conversation as a formatted string.
        
        Args:
            session_id: Session identifier
            
        Returns:
            Formatted conversation string
        """
        messages = self.get_messages(session_id)
        
        context = []
        for msg in messages:
            role = msg.get("role", "unknown")
            content = msg.get("content", "")
            metadata = msg.get("metadata", {})
            
            if role == "agent":
                agent_name = metadata.get("agent_name", "Agent")
                context.append(f"{agent_name}: {content}")
            elif role == "human":
                context.append(f"Human: {content}")
            elif role == "moderator":
                context.append(f"Moderator: {content}")
            else:
                context.append(f"{role}: {content}")
        
        return "\n\n".join(context)
    
    def _get_filepath(self, session_id: str) -> str:
        """Get filepath for a session."""
        return os.path.join(self.full_path, f"{session_id}.json")
    
    def _save(self, session_id: str, data: Dict):
        """Save session data."""
        filepath = self._get_filepath(session_id)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def _load(self, session_id: str) -> Optional[Dict]:
        """Load session data."""
        filepath = self._get_filepath(session_id)
        if not os.path.exists(filepath):
            return None
        
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def display_session(self, session_id: str):
        """Display a chat session in a formatted way."""
        data = self._load(session_id)
        if data is None:
            print(f"Session {session_id} not found")
            return
        
        print("\n" + "="*60)
        print(f"Chat Session: {data['checkpoint']} v{data['version']}")
        print(f"Created: {data['created_at']}")
        print("="*60 + "\n")
        
        messages = data.get("messages", [])
        for msg in messages:
            role = msg.get("role", "unknown")
            content = msg.get("content", "")
            metadata = msg.get("metadata", {})
            
            if role == "agent":
                agent_name = metadata.get("agent_name", "Agent")
                print(f"🤖 {agent_name}:")
            elif role == "human":
                print(f"👤 Human:")
            elif role == "moderator":
                print(f"⚖️  Moderator:")
            else:
                print(f"{role}:")
            
            print(f"   {content}\n")
        
        print("="*60 + "\n")
