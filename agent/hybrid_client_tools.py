"""
Hybrid Client with Tool Support
Routes between Ollama (Qwen 2.5 7B) and OpenAI (GPT-4o-mini)
"""
from typing import List, Dict, Optional, Callable
from agent.ollama_with_tools import OllamaClientWithTools, Message
from agent.openai_with_tools import OpenAIClientWithTools


class HybridClientWithTools:
    """
    Intelligent hybrid client that routes between:
    - Primary: Ollama Qwen 2.5 7B (local, free, fast)
    - Fallback: OpenAI GPT-4o-mini (API, reliable, costs $)
    
    Strategy:
    1. Try Ollama Qwen 2.5 7B first (90% of queries)
    2. If Qwen fails or unavailable, use GPT-4o-mini
    3. Track success rates for both models
    """
    
    def __init__(
        self,
        ollama_model: str = "qwen2.5:7b",
        openai_api_key: str = "",
        openai_model: str = "gpt-4o-mini",
        prefer_local: bool = True
    ):
        """
        Initialize hybrid client
        
        Args:
            ollama_model: Ollama model name
            openai_api_key: OpenAI API key
            openai_model: OpenAI model name
            prefer_local: Try local model first
        """
        self.prefer_local = prefer_local
        
        # Initialize Ollama client
        try:
            self.ollama = OllamaClientWithTools(model=ollama_model)
            self.ollama_available = self.ollama.is_available()
            if self.ollama_available:
                print(f"  ✅ Ollama {ollama_model} available (primary)")
            else:
                print(f"  ⚠️  Ollama {ollama_model} not available")
                print(f"     Run: ollama pull {ollama_model}")
        except Exception as e:
            print(f"  ⚠️  Ollama initialization failed: {e}")
            self.ollama = None
            self.ollama_available = False
        
        # Initialize OpenAI client
        if openai_api_key:
            self.openai = OpenAIClientWithTools(
                api_key=openai_api_key,
                model=openai_model
            )
            print(f"  ✅ OpenAI {openai_model} configured (fallback)")
        else:
            self.openai = None
            print("  ⚠️  No OpenAI API key - local only mode")
        
        # Stats
        self.stats = {
            "ollama_success": 0,
            "ollama_failures": 0,
            "openai_calls": 0,
            "total_queries": 0
        }
    
    def register_tool(self, name: str, function: Callable, definition: Dict):
        """Register tool with both clients"""
        if self.ollama:
            self.ollama.register_tool(name, function, definition)
        if self.openai:
            self.openai.register_tool(name, function, definition)
    
    def generate_with_tools(
        self,
        messages: List[Message],
        max_tokens: int = 2048,
        temperature: float = 0.7,
        max_tool_iterations: int = 5,
        force_model: Optional[str] = None
    ) -> tuple[str, str]:
        """
        Generate response with intelligent routing
        
        Args:
            messages: Conversation history
            max_tokens: Max tokens
            temperature: Sampling temperature
            max_tool_iterations: Max tool calls
            force_model: Force "ollama" or "openai"
            
        Returns:
            (response_text, model_used)
        """
        self.stats["total_queries"] += 1
        
        # Determine which model to try
        if force_model == "openai":
            return self._use_openai(messages, max_tokens, temperature, max_tool_iterations)
        
        if force_model == "ollama" or (self.prefer_local and self.ollama_available):
            # Try Ollama first
            try:
                print("  🎯 Using Qwen 2.5 7B (local)")
                response = self.ollama.generate_with_tools(
                    messages, max_tokens, temperature, max_tool_iterations
                )
                self.stats["ollama_success"] += 1
                return response, "qwen-2.5-7b (ollama)"
                
            except Exception as e:
                print(f"  ⚠️  Qwen failed: {e}")
                self.stats["ollama_failures"] += 1
                
                # Fallback to OpenAI
                if self.openai:
                    print("  🔄 Falling back to GPT-4o-mini (API)")
                    return self._use_openai(messages, max_tokens, temperature, max_tool_iterations)
                else:
                    raise RuntimeError("Ollama failed and no OpenAI fallback available")
        
        # Use OpenAI if no local preference or Ollama unavailable
        return self._use_openai(messages, max_tokens, temperature, max_tool_iterations)
    
    def _use_openai(
        self,
        messages: List[Message],
        max_tokens: int,
        temperature: float,
        max_tool_iterations: int
    ) -> tuple[str, str]:
        """Use OpenAI API"""
        if not self.openai:
            raise RuntimeError("OpenAI client not available")
        
        print("  🎯 Using GPT-4o-mini (API)")
        response = self.openai.generate_with_tools(
            messages, max_tokens, temperature, max_tool_iterations
        )
        self.stats["openai_calls"] += 1
        return response, "gpt-4o-mini (openai)"
    
    def generate(
        self,
        messages: List[Message],
        max_tokens: int = 2048,
        temperature: float = 0.7,
        stream: bool = False
    ) -> str:
        """Main generation - routes through hybrid system"""
        response, model = self.generate_with_tools(messages, max_tokens, temperature)
        return response
    
    def get_stats(self) -> Dict:
        """Get usage statistics"""
        total = self.stats["total_queries"]
        if total == 0:
            return {"message": "No queries yet"}
        
        ollama_total = self.stats["ollama_success"] + self.stats["ollama_failures"]
        ollama_success_rate = (
            (self.stats["ollama_success"] / ollama_total * 100)
            if ollama_total > 0 else 0
        )
        
        return {
            "total_queries": total,
            "ollama_success": self.stats["ollama_success"],
            "ollama_failures": self.stats["ollama_failures"],
            "ollama_success_rate": f"{ollama_success_rate:.1f}%",
            "openai_calls": self.stats["openai_calls"],
            "cost_savings_estimate": f"${self.stats['ollama_success'] * 0.0003:.4f} saved"
        }


# Test
if __name__ == "__main__":
    import os
    from dotenv import load_dotenv
    from datetime import datetime
    
    load_dotenv()
    
    # Initialize hybrid client
    client = HybridClientWithTools(
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        prefer_local=True
    )
    
    # Register test tool
    def get_current_date() -> str:
        return datetime.now().strftime("%B %d, %Y")
    
    client.register_tool(
        name="get_current_date",
        function=get_current_date,
        definition={
            "type": "function",
            "function": {
                "name": "get_current_date",
                "description": "Get the current date",
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            }
        }
    )
    
    # Test
    print("\n🧪 Testing hybrid tool calling...\n")
    messages = [Message(role="user", content="What is today's date?")]
    response, model = client.generate_with_tools(messages)
    print(f"\n✅ Response ({model}): {response}")
    print(f"\n📊 Stats: {client.get_stats()}")
