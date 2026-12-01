"""
Ollama Client with Function Calling Support (Qwen 2.5 7B)
Uses Ollama's native tool calling via Hermes-style templates
"""
import ollama
from typing import List, Dict, Optional, Callable
import json


class Message:
    """Standard message format"""
    def __init__(self, role: str, content: str):
        self.role = role
        self.content = content


class OllamaClientWithTools:
    """
    Ollama client for Qwen 2.5 7B with function calling
    
    Uses Ollama's native tool support (Hermes-style template)
    Provides same interface as OpenAIClientWithTools for easy swapping
    """
    
    def __init__(self, model: str = "qwen2.5:7b", host: str = "http://localhost:11434"):
        self.model = model
        self.host = host
        self.client = ollama.Client(host=host)
        self.available_tools = {}  # name -> function mapping
        self.tool_definitions = []  # OpenAI-compatible tool definitions
        
    def register_tool(self, name: str, function: Callable, definition: Dict):
        """
        Register a tool that the model can call
        
        Args:
            name: Tool name (must match definition)
            function: Python function to execute
            definition: OpenAI-compatible function definition dict
        """
        self.available_tools[name] = function
        self.tool_definitions.append(definition)
        print(f"  ✓ Registered tool (Ollama): {name}")
    
    def generate_with_tools(
        self,
        messages: List[Message],
        max_tokens: int = 2048,
        temperature: float = 0.7,
        max_tool_iterations: int = 5
    ) -> str:
        """
        Generate response with automatic tool use via Ollama
        
        Args:
            messages: Conversation history
            max_tokens: Max tokens in response
            temperature: Sampling temperature
            max_tool_iterations: Max tool calls before forcing response
            
        Returns:
            Final response text
        """
        # Convert to Ollama format
        ollama_messages = [
            {"role": msg.role, "content": msg.content}
            for msg in messages
        ]
        
        iteration = 0
        
        while iteration < max_tool_iterations:
            iteration += 1
            
            try:
                # Call Ollama with tools available
                response = self.client.chat(
                    model=self.model,
                    messages=ollama_messages,
                    tools=self.tool_definitions if self.tool_definitions else None,
                    options={
                        "temperature": temperature,
                        "num_predict": max_tokens
                    }
                )
                
                message = response['message']
                
                # Check if model wants to use tools
                if 'tool_calls' in message and message['tool_calls']:
                    # Model requested tool use
                    print(f"  🔧 Qwen requested {len(message['tool_calls'])} tool(s)")
                    
                    # Add assistant's tool request to conversation
                    ollama_messages.append(message)
                    
                    # Execute each tool call
                    for tool_call in message['tool_calls']:
                        function_name = tool_call['function']['name']
                        function_args = tool_call['function']['arguments']
                        
                        print(f"    → Calling {function_name}({function_args})")
                        
                        # Execute the tool
                        if function_name in self.available_tools:
                            try:
                                result = self.available_tools[function_name](**function_args)
                                result_str = json.dumps(result) if not isinstance(result, str) else result
                            except Exception as e:
                                result_str = f"Error executing {function_name}: {str(e)}"
                                print(f"      ❌ {result_str}")
                        else:
                            result_str = f"Error: Unknown tool {function_name}"
                            print(f"      ❌ {result_str}")
                        
                        # Add tool result to conversation
                        ollama_messages.append({
                            "role": "tool",
                            "content": result_str
                        })
                    
                    # Continue loop - model will use tool results
                    
                else:
                    # Model provided final answer (no tool use)
                    return message['content']
                    
            except Exception as e:
                print(f"      ❌ Ollama error: {e}")
                raise  # Re-raise for fallback handling
        
        # Max iterations reached
        return message.get('content', "I apologize, I couldn't complete that request.")
    
    def generate(
        self,
        messages: List[Message],
        max_tokens: int = 2048,
        temperature: float = 0.7,
        stream: bool = False
    ) -> str:
        """
        Main generation method
        Automatically uses tools if registered
        """
        if self.tool_definitions:
            return self.generate_with_tools(messages, max_tokens, temperature)
        else:
            # Simple generation without tools
            ollama_messages = [
                {"role": msg.role, "content": msg.content}
                for msg in messages
            ]
            
            response = self.client.chat(
                model=self.model,
                messages=ollama_messages,
                options={
                    "temperature": temperature,
                    "num_predict": max_tokens
                }
            )
            
            return response['message']['content']
    
    def is_available(self) -> bool:
        """Check if Ollama and Qwen 2.5 7B are available"""
        try:
            models = self.client.list()
            return any(self.model in m['name'] for m in models['models'])
        except:
            return False


# Test the Ollama tool system
if __name__ == "__main__":
    from datetime import datetime
    
    # Initialize client
    client = OllamaClientWithTools(model="qwen2.5:7b")
    
    if not client.is_available():
        print("❌ Qwen 2.5 7B not available!")
        print("   Run: ollama pull qwen2.5:7b")
        exit(1)
    
    # Define a simple test tool
    def get_current_date() -> str:
        return datetime.now().strftime("%B %d, %Y")
    
    # Register it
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
    print("\n🧪 Testing Ollama tool calling with Qwen 2.5 7B...\n")
    messages = [Message(role="user", content="What is today's date?")]
    response = client.generate_with_tools(messages)
    print(f"\n✅ Response: {response}")
