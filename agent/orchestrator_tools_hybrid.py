"""
Balloon Boy Agent with Hybrid Tool Integration
Uses Qwen 2.5 7B locally with GPT-4o-mini fallback
"""
from typing import List, Optional, Dict
from dataclasses import dataclass
from datetime import datetime
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from memory.system import MemorySystem
from config.settings import settings

# Import the Message class
class Message:
    def __init__(self, role: str, content: str):
        self.role = role
        self.content = content

@dataclass
class ConversationState:
    """Current state of the conversation"""
    messages: List[Message]
    user_profile_loaded: bool = False

class BalloonBoyAgentWithTools:
    """
    Main AI agent with hybrid tool integration
    
    Features:
    - Primary: Qwen 2.5 7B local (free, fast, private)
    - Fallback: GPT-4o-mini API (reliable, costs $)
    - Web search, date/time, code execution
    - Conversation memory & user profile
    """
    
    def __init__(self, prefer_local: bool = True):
        print("🎈 Initializing Balloon Boy Agent with Tools...")
        
        # Import here to avoid circular dependencies
        from tools.manager import ToolManager
        from agent.hybrid_client_tools import HybridClientWithTools
        
        # Initialize tool manager
        print("  🔧 Loading tools...")
        self.tool_manager = ToolManager()
        
        # Initialize hybrid LLM client
        print("  🤖 Initializing hybrid AI system...")
        openai_key = settings.model.openai_api_key
        
        self.llm = HybridClientWithTools(
            ollama_model="qwen2.5:7b",
            openai_api_key=openai_key,
            openai_model=settings.model.openai_model,
            prefer_local=prefer_local
        )
        
        # Register all tools with the LLM
        print("  🔌 Registering tools with AI...")
        for tool_def in self.tool_manager.get_tool_definitions():
            tool_name = tool_def["function"]["name"]
            # Use closure to capture tool_name correctly
            def make_tool_func(name):
                return lambda **kwargs: self.tool_manager.execute_tool(name, **kwargs)
            
            self.llm.register_tool(
                name=tool_name,
                function=make_tool_func(tool_name),
                definition=tool_def
            )
        
        # Initialize memory
        print("  💾 Loading memory system...")
        self.memory = MemorySystem(
            chroma_dir=settings.memory.chroma_dir,
            sqlite_path=settings.memory.sqlite_path
        )
        
        # System prompt
        self.system_prompt = self._build_system_prompt()
        
        # Stats
        self.stats = {"total_queries": 0, "tool_calls": 0}
        
        print("  ✅ Balloon Boy ready with hybrid tools!\n")
    
    def _build_system_prompt(self) -> str:
        """Build system prompt"""
        return """You are Balloon Boy, an AI-powered animatronic assistant.

You have access to tools that let you:
- Get the current date and time
- Search the web for current information
- Search for recent news
- Execute Python code
- Control the computer (browser, etc.)
- Generate resumes
- And more!

Use these tools whenever you need real-time information or to perform actions.

Your personality:
- Friendly and helpful
- Clear and concise
- Use the user's name and personal details when relevant
- Reference past conversations when appropriate

Always use your tools when appropriate - don't guess about current information!"""
    
    def chat(
        self,
        user_message: str,
        include_memory: bool = True,
        verbose: bool = True,
        force_model: Optional[str] = None
    ) -> str:
        """
        Main chat interface with hybrid tool support
        
        Args:
            user_message: User's input
            include_memory: Include memory context
            verbose: Print debug info
            force_model: Force "ollama" or "openai"
            
        Returns:
            Assistant's response
        """
        # Build context from memory
        context = ""
        if include_memory:
            context = self.memory.build_context_prompt(
                current_query=user_message,
                include_profile=True,
                include_relevant_memories=True,
                n_memories=3
            )
        
        # Prepare messages
        messages = []
        
        # System prompt with context
        full_system = self.system_prompt
        if context:
            full_system += f"\n\n{context}"
        messages.append(Message(role="system", content=full_system))
        
        # Recent conversation history
        recent_history = self.memory.get_recent_conversations(n=5)
        for conv in recent_history:
            messages.append(Message(role="user", content=conv["user"]))
            messages.append(Message(role="assistant", content=conv["assistant"]))
        
        # Current message
        messages.append(Message(role="user", content=user_message))
        
        # Generate with hybrid tools
        try:
            response, model_used = self.llm.generate_with_tools(
                messages,
                force_model=force_model
            )
            
            # Store in memory
            self.memory.remember_conversation(
                user_msg=user_message,
                assistant_response=response,
                model_used=model_used,
                complexity_score=0.0
            )
            
            self.stats["total_queries"] += 1
            
            return response
            
        except Exception as e:
            error_msg = f"Error: {e}"
            print(f"❌ {error_msg}")
            return f"I apologize, I encountered an error: {str(e)}"
    
    def learn_fact(self, category: str, key: str, value: str):
        """Teach Balloon Boy a fact"""
        self.memory.remember_fact(category, key, value)
        print(f"  ✓ Learned: {category}.{key} = {value}")
    
    def get_profile(self) -> Dict:
        """Get user profile"""
        return self.memory.get_user_profile()
    
    def get_stats(self) -> Dict:
        """Get statistics"""
        return {
            "queries": self.stats["total_queries"],
            "llm_stats": self.llm.get_stats(),
            "memory": self.memory.get_stats()
        }
    
    def shutdown(self):
        """Clean shutdown"""
        print("\n👋 Shutting down Balloon Boy...")
        self.memory.close()
        print("  ✓ Memory saved")


# Interactive CLI
def interactive_cli():
    """Interactive command-line interface with hybrid tools"""
    import readline
    
    print("=" * 60)
    print("🎈 BALLOON BOY - Hybrid Chat with Tools")
    print("=" * 60)
    print("\nCommands:")
    print("  /learn <category> <key> <value> - Teach a fact")
    print("  /profile - Show user profile")
    print("  /stats - Show statistics")
    print("  /local - Force Qwen 2.5 7B for next query")
    print("  /api - Force GPT-4o-mini for next query")
    print("  /paste - Enter multi-line input mode")
    print("  /quit or /exit - Exit")
    print("\nMulti-line input:")
    print("  • Type /paste then paste text, type 'END' on new line")
    print("  • Or end your message with \\ to continue on next line")
    print("\n" + "=" * 60 + "\n")
    
    # Initialize agent
    try:
        agent = BalloonBoyAgentWithTools(prefer_local=True)
    except ValueError as e:
        print(f"❌ {e}")
        sys.exit(1)
    
    force_model = None
    
    try:
        while True:
            # Get input
            try:
                user_input = input("\n💬 You: ").strip()
            except EOFError:
                break
            
            if not user_input:
                continue
            
            # Check for multi-line input mode
            if user_input.endswith('\\'):
                # Backslash continuation
                print("     (Multi-line mode - type 'END' on new line when done)")
                lines = [user_input[:-1]]
                
                while True:
                    try:
                        line = input("     ... ").strip()
                        if line.upper() == 'END':
                            break
                        lines.append(line)
                    except EOFError:
                        break
                
                user_input = '\n'.join(lines)
                print(f"     ✓ Got {len(lines)} lines of input\n")
            
            # /paste command
            elif user_input.lower() == '/paste':
                print("     📋 Multi-line mode - paste your text, then type 'END' on new line")
                lines = []
                
                while True:
                    try:
                        line = input("     ... ")
                        if line.strip().upper() == 'END':
                            break
                        lines.append(line)
                    except EOFError:
                        break
                
                user_input = '\n'.join(lines)
                print(f"     ✓ Got {len(lines)} lines of input\n")
            
            # Handle commands
            if user_input.startswith("/"):
                parts = user_input.split(maxsplit=3)
                command = parts[0].lower()
                
                if command in ["/quit", "/exit"]:
                    break
                    
                elif command == "/learn":
                    if len(parts) == 4:
                        _, category, key, value = parts
                        agent.learn_fact(category, key, value)
                    else:
                        print("  Usage: /learn <category> <key> <value>")
                        
                elif command == "/profile":
                    profile = agent.get_profile()
                    print("\n📋 User Profile:")
                    for category, facts in profile.items():
                        print(f"\n  {category.title()}:")
                        for key, value in facts.items():
                            print(f"    • {key}: {value}")
                            
                elif command == "/stats":
                    stats = agent.get_stats()
                    print("\n📊 Statistics:")
                    print(f"  • Total queries: {stats['queries']}")
                    print(f"\n  Hybrid LLM Stats:")
                    for key, value in stats['llm_stats'].items():
                        print(f"    • {key}: {value}")
                    print(f"\n  Memory:")
                    print(f"    • Conversations: {stats['memory']['total_conversations']}")
                    print(f"    • Facts learned: {stats['memory']['total_facts']}")
                
                elif command == "/local":
                    force_model = "ollama"
                    print("  → Next query will use Qwen 2.5 7B (local)")
                    
                elif command == "/api":
                    force_model = "openai"
                    print("  → Next query will use GPT-4o-mini (API)")
                    
                else:
                    print(f"  Unknown command: {command}")
                    
                continue
            
            # Regular chat with hybrid tools
            print("\n🤖 Balloon Boy:", end=" ", flush=True)
            response = agent.chat(user_input, verbose=True, force_model=force_model)
            print(f"{response}")
            
            # Reset force_model after use
            force_model = None
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted")
    finally:
        agent.shutdown()
        print("\nGoodbye! 👋\n")


if __name__ == "__main__":
    interactive_cli()
