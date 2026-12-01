"""
Computer Control System - Vision-Based Automation
AI controls your computer like a human using screenshots + GPT-4o Vision
"""
import pyautogui
import time
import base64
from io import BytesIO
from typing import Dict, List, Tuple, Optional
from pathlib import Path
from PIL import Image
import json

class ComputerController:
    """
    Low-level computer control using PyAutoGUI
    
    Capabilities:
    - Take screenshots
    - Move mouse and click
    - Type text
    - Press keyboard shortcuts
    
    Safety Features:
    - Fail-safe (move mouse to corner to abort)
    - Pause between actions
    - Human-speed movements (not instant)
    """
    
    def __init__(self, safety_pause: float = 0.5):
        """
        Args:
            safety_pause: Pause between actions (seconds) for safety
        """
        # Safety settings
        pyautogui.FAILSAFE = True  # Move mouse to corner to abort
        pyautogui.PAUSE = safety_pause  # Pause between actions
        
        # Get screen dimensions
        self.screen_width, self.screen_height = pyautogui.size()
        
        print(f"  🖥️  Screen: {self.screen_width}x{self.screen_height}")
        print(f"  ⚠️  SAFETY: Move mouse to corner to abort!")
        print(f"  ⏱️  Pause between actions: {safety_pause}s")
    
    def take_screenshot(self, save_path: Optional[str] = None) -> Image.Image:
        """
        Capture screenshot of entire screen
        
        Args:
            save_path: Optional path to save screenshot
            
        Returns:
            PIL Image object
        """
        screenshot = pyautogui.screenshot()
        
        if save_path:
            screenshot.save(save_path)
            
        return screenshot
    
    def screenshot_to_base64(self, screenshot: Image.Image) -> str:
        """
        Convert screenshot to base64 WITH coordinate grid overlay
        
        Args:
            screenshot: PIL Image
            
        Returns:
            Base64 encoded string
        """
        # Import grid injector
        from tools.screenshot_grid import ScreenshotGridInjector
        
        # Add coordinate grid to screenshot
        grid_injector = ScreenshotGridInjector(
            grid_spacing=100,
            color="cyan",
            label_color="yellow"
        )
        screenshot_with_grid = grid_injector.add_grid(screenshot)
        
        # Resize if too large (GPT-4o has image size limits)
        max_dimension = 2000
        if max(screenshot_with_grid.size) > max_dimension:
            ratio = max_dimension / max(screenshot_with_grid.size)
            new_size = tuple(int(dim * ratio) for dim in screenshot_with_grid.size)
            screenshot_with_grid = screenshot_with_grid.resize(new_size, Image.LANCZOS)
        
        # Convert to base64
        buffered = BytesIO()
        screenshot_with_grid.save(buffered, format="PNG")
        img_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
        
        return img_base64
    
    def click(self, x: int, y: int, button: str = 'left', clicks: int = 1):
        """
        Click at coordinates
        
        Args:
            x, y: Screen coordinates
            button: 'left', 'right', or 'middle'
            clicks: Number of clicks (1=single, 2=double)
        """
        # Move to position first (human-like)
        pyautogui.moveTo(x, y, duration=0.3)
        time.sleep(0.1)
        
        # Click
        pyautogui.click(x, y, clicks=clicks, button=button)
        print(f"    → Clicked ({x}, {y}) {clicks}x with {button} button")
    
    def type_text(self, text: str, interval: float = 0.05):
        """
        Type text character by character (human-like)
        
        Args:
            text: Text to type
            interval: Delay between keystrokes (seconds)
        """
        pyautogui.write(text, interval=interval)
        print(f"    → Typed: '{text}'")
    
    def press_key(self, key: str, presses: int = 1):
        """
        Press a keyboard key
        
        Args:
            key: Key name (e.g., 'enter', 'tab', 'esc')
            presses: Number of times to press
        """
        pyautogui.press(key, presses=presses)
        print(f"    → Pressed '{key}' {presses}x")
    
    def hotkey(self, *keys):
        """
        Press key combination (e.g., Ctrl+C)
        
        Args:
            *keys: Keys to press simultaneously
        """
        pyautogui.hotkey(*keys)
        print(f"    → Hotkey: {'+'.join(keys)}")
    
    def scroll(self, clicks: int):
        """
        Scroll mouse wheel
        
        Args:
            clicks: Positive=scroll up, Negative=scroll down
        """
        pyautogui.scroll(clicks)
        print(f"    → Scrolled {clicks} clicks")
    
    def get_mouse_position(self) -> Tuple[int, int]:
        """Get current mouse position"""
        return pyautogui.position()
    
    def get_pixel_color(self, x: int, y: int) -> Tuple[int, int, int]:
        """Get RGB color of pixel at coordinates"""
        return pyautogui.pixel(x, y)


class VisionAnalyzer:
    """
    Analyzes screenshots using GPT-4o Vision
    Decides what actions to take based on what it sees
    """
    
    def __init__(self, openai_client):
        """
        Args:
            openai_client: OpenAI client with GPT-4o vision model
        """
        self.client = openai_client
        
    def analyze_screen(
        self,
        screenshot_base64: str,
        task: str,
        previous_actions: List[str] = None
    ) -> Dict:
        """
        Analyze screenshot and decide next action
        
        Args:
            screenshot_base64: Base64 encoded screenshot
            task: What we're trying to accomplish
            previous_actions: What we've done so far
            
        Returns:
            {
                "action": "click" | "type" | "key" | "scroll" | "done",
                "parameters": {...},
                "reasoning": "...",
                "task_complete": bool
            }
        """
        # Build prompt
        history = ""
        if previous_actions:
            history = "Previous actions:\n" + "\n".join(f"- {a}" for a in previous_actions[-5:])
        
        prompt = f"""You are controlling a computer to complete this task:
TASK: {task}

{history}

🎯 COORDINATE GRID ASSISTANCE:
The screenshot has a CYAN COORDINATE GRID overlay to help you find accurate positions:
- Cyan vertical lines every 100 pixels labeled with X coordinates (100, 200, 300...)
- Cyan horizontal lines every 100 pixels labeled with Y coordinates (100, 200, 300...)  
- Yellow labels at major intersections: (200,200), (400,400), (600,600), etc.

TO FIND ACCURATE COORDINATES:
1. Locate the element you want to click in the screenshot
2. Find the nearest cyan grid lines on both X and Y axes
3. Read the coordinate labels
4. Interpolate the exact position between grid lines

Example: Element is between x=300 and x=400 lines, closer to 400 = approximately x=370
         Element is between y=0 and y=100 lines, near the top = approximately y=30
         Coordinates: (370, 30)

Analyze the screenshot and decide the NEXT SINGLE action.

Available actions (choose ONE):

1. click - Click at EXACT coordinates using the grid as reference
   {{"action": "click", "x": 370, "y": 85, "reasoning": "Address bar is between 300-400 vertical grid lines (approximately x=370) and between 0-100 horizontal lines (approximately y=85)"}}

2. type - Type text (only if input field is focused)
   {{"action": "type", "text": "youtube.com", "reasoning": "Type URL into the focused address bar"}}

3. key - Press keyboard key or shortcut
   {{"action": "key", "key": "enter", "reasoning": "Submit the URL"}}
   Common: "enter", "esc", "tab", "alt+tab", "super"

4. scroll - Scroll the current window  
   {{"action": "scroll", "amount": 3, "reasoning": "Scroll down"}}

5. done - Task complete
   {{"action": "done", "reasoning": "YouTube page is now visible"}}

CRITICAL: 
- USE THE GRID LINES to find accurate coordinates - don't guess!
- In your reasoning, describe which grid lines you're using
- Be specific: "Between x=300 and x=400, closer to x=350"
- Return ONLY JSON

Respond with JSON:"""

        # Call GPT-4o Vision with strict JSON formatting
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a computer control agent. You must ONLY respond with valid JSON. Never respond conversationally. Always return a JSON object with 'action', 'reasoning', and relevant parameters."
                    },
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": prompt
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/png;base64,{screenshot_base64}",
                                    "detail": "high"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=500,
                temperature=0.3
                # response_format doesn't work with vision inputs - removed
            )
        except Exception as e:
            print(f"    ❌ GPT-4o API call failed: {e}")
            return {
                "action": "done",
                "reasoning": f"API error: {e}",
                "task_complete": False
            }
        
        # Check if we got a valid response
        if not response.choices:
            print(f"    ❌ No response choices returned")
            return {
                "action": "done",
                "reasoning": "Empty response from API",
                "task_complete": False
            }
        
        message = response.choices[0].message
        
        # Check if content exists
        if message.content is None:
            print(f"    ❌ Response content is None")
            print(f"    🐛 Full message object: {message}")
            
            # Check for refusal
            if hasattr(message, 'refusal') and message.refusal:
                print(f"    ⚠️  Model refused: {message.refusal}")
                return {
                    "action": "done",
                    "reasoning": f"Model refused to respond: {message.refusal}",
                    "task_complete": False
                }
            
            return {
                "action": "done",
                "reasoning": "No content in response",
                "task_complete": False
            }
        
        decision_text = message.content.strip()
        
        # DEBUG: Print what we got from GPT-4o
        print(f"    🐛 Raw GPT-4o response: {decision_text[:200]}...")
        
        # The response should be pure JSON due to response_format parameter
        # But let's handle edge cases
        if "```json" in decision_text:
            decision_text = decision_text.split("```json")[1].split("```")[0].strip()
        elif "```" in decision_text:
            decision_text = decision_text.split("```")[1].split("```")[0].strip()
        
        try:
            decision = json.loads(decision_text)
            
            # Validate required fields
            if "action" not in decision:
                print(f"    ⚠️  Response missing 'action' field: {decision_text[:200]}")
                return {
                    "action": "done",
                    "reasoning": "Invalid response format, aborting",
                    "task_complete": False
                }
            
            return decision
            
        except json.JSONDecodeError as e:
            print(f"    ⚠️  Failed to parse JSON response")
            print(f"    Raw response: {decision_text[:300]}")
            
            # If it's still being conversational, it might mean it can't complete the task
            if any(phrase in decision_text.lower() for phrase in ["i can't", "unable to", "i cannot", "guide you"]):
                return {
                    "action": "done",
                    "reasoning": "Model indicated it cannot complete this task",
                    "task_complete": False,
                    "error": decision_text[:200]
                }
            
            return {
                "action": "done",
                "reasoning": f"Parse error: {e}",
                "task_complete": False,
                "raw_response": decision_text[:200]
            }


class ComputerAgent:
    """
    High-level agent that uses vision to control computer
    
    This is the "Computer Use" pattern:
    1. Take screenshot
    2. Analyze with vision model
    3. Execute action
    4. Repeat until task complete
    """
    
    def __init__(self, openai_api_key: str):
        """
        Args:
            openai_api_key: OpenAI API key (needs GPT-4o access)
        """
        from openai import OpenAI
        
        self.controller = ComputerController(safety_pause=0.5)
        
        # Initialize OpenAI client for vision
        self.openai_client = OpenAI(api_key=openai_api_key)
        self.vision = VisionAnalyzer(self.openai_client)
        
        # Execution history
        self.action_history = []
        
        # Safety limits
        self.max_iterations = 20  # Prevent infinite loops
        self.screenshot_dir = Path.home() / "balloon_boy_screenshots"
        self.screenshot_dir.mkdir(exist_ok=True)
    
    def execute_task(
        self,
        task: str,
        confirm_each_action: bool = True,
        save_screenshots: bool = True
    ) -> Dict:
        """
        Execute a computer control task
        
        Args:
            task: What to accomplish (e.g., "Search YouTube for robotics tutorials")
            confirm_each_action: Ask for confirmation before each action
            save_screenshots: Save screenshots for debugging
            
        Returns:
            {
                "status": "success" | "failed" | "aborted",
                "actions_taken": [...],
                "screenshots_saved": [...]
            }
        """
        print(f"\n🎯 Task: {task}")
        print(f"  ⚠️  Safety: Move mouse to corner to abort!")
        
        if confirm_each_action:
            print(f"  ℹ️  Confirmation required before each action")
            response = input("\n  Start task? (yes/no): ")
            if response.lower() != 'yes':
                return {"status": "aborted", "reason": "User cancelled"}
        
        iteration = 0
        screenshots_saved = []
        
        while iteration < self.max_iterations:
            iteration += 1
            print(f"\n  📸 Iteration {iteration}/{self.max_iterations}")
            
            # Step 1: Take screenshot
            screenshot = self.controller.take_screenshot()
            
            # Step 2: Add grid for AI analysis
            from tools.screenshot_grid import ScreenshotGridInjector
            grid_injector = ScreenshotGridInjector(grid_spacing=100)
            screenshot_with_grid = grid_injector.add_grid(screenshot)
            
            # Step 3: Save the gridded version (so we can see what AI sees)
            if save_screenshots:
                screenshot_path = self.screenshot_dir / f"step_{iteration:02d}.png"
                screenshot_with_grid.save(screenshot_path)
                screenshots_saved.append(str(screenshot_path))
            
            # Step 4: Convert to base64 (without re-adding grid)
            buffered = BytesIO()
            
            # Resize if too large
            img_to_send = screenshot_with_grid
            max_dimension = 2000
            if max(img_to_send.size) > max_dimension:
                ratio = max_dimension / max(img_to_send.size)
                new_size = tuple(int(dim * ratio) for dim in img_to_send.size)
                img_to_send = img_to_send.resize(new_size, Image.LANCZOS)
            
            img_to_send.save(buffered, format="PNG")  # Correct order!
            screenshot_b64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
            
            # Step 3: Analyze with vision model
            print(f"  🧠 Analyzing screen with GPT-4o Vision...")
            try:
                decision = self.vision.analyze_screen(
                    screenshot_b64,
                    task,
                    self.action_history
                )
                
                print(f"  💭 Decision: {decision.get('action')} - {decision.get('reasoning')}")
                
                # Debug: show full decision if there's an error field
                if decision.get('error') or decision.get('raw_response'):
                    print(f"  🐛 DEBUG - Full decision: {decision}")
                    
            except Exception as e:
                print(f"  ❌ Vision analysis crashed: {e}")
                import traceback
                traceback.print_exc()
                return {
                    "status": "failed",
                    "error": f"Vision analysis error: {e}",
                    "actions_taken": self.action_history,
                    "screenshots_saved": screenshots_saved
                }
            
            # Step 4: Check if done
            if decision.get("action") == "done":
                print(f"  ✅ Task complete!")
                return {
                    "status": "success",
                    "actions_taken": self.action_history,
                    "screenshots_saved": screenshots_saved,
                    "iterations": iteration
                }
            
            # Step 5: Confirm action (if required)
            if confirm_each_action:
                print(f"\n  ⚡ Proposed action: {decision}")
                response = input("  Execute this action? (yes/no/abort): ")
                
                if response.lower() == 'abort':
                    return {"status": "aborted", "reason": "User aborted"}
                elif response.lower() != 'yes':
                    print("    Skipping action...")
                    continue
            
            # Step 6: Execute action
            try:
                self._execute_action(decision)
                
                # Record action
                action_desc = f"{decision['action']}: {decision.get('reasoning')}"
                self.action_history.append(action_desc)
                
                # Wait for screen to update
                time.sleep(1.0)
                
            except Exception as e:
                print(f"    ❌ Action failed: {e}")
                return {
                    "status": "failed",
                    "error": str(e),
                    "actions_taken": self.action_history,
                    "screenshots_saved": screenshots_saved
                }
        
        # Max iterations reached
        print(f"  ⚠️  Max iterations ({self.max_iterations}) reached")
        return {
            "status": "incomplete",
            "actions_taken": self.action_history,
            "screenshots_saved": screenshots_saved,
            "iterations": iteration
        }
    
    def _execute_action(self, decision: Dict):
        """Execute the decided action"""
        action = decision.get("action")
        
        if action == "click":
            x = decision.get("x")
            y = decision.get("y")
            clicks = decision.get("clicks", 1)
            button = decision.get("button", "left")
            
            if x is None or y is None:
                raise ValueError("Click action requires x and y coordinates")
            
            self.controller.click(x, y, button=button, clicks=clicks)
            
        elif action == "type":
            text = decision.get("text")
            if not text:
                raise ValueError("Type action requires text parameter")
            
            self.controller.type_text(text, interval=0.05)
            
        elif action == "key":
            key = decision.get("key")
            if not key:
                raise ValueError("Key action requires key parameter")
            
            # Handle hotkey combinations (e.g., "alt+tab", "ctrl+c")
            if "+" in key:
                keys = key.split("+")
                self.controller.hotkey(*keys)
            else:
                presses = decision.get("presses", 1)
                self.controller.press_key(key, presses=presses)
            
        elif action == "scroll":
            amount = decision.get("amount", 0)
            self.controller.scroll(amount)
            
        elif action == "hotkey":
            keys = decision.get("keys", [])
            if not keys:
                raise ValueError("Hotkey action requires keys list")
            
            self.controller.hotkey(*keys)
            
        else:
            raise ValueError(f"Unknown action: {action}")


# Function definition for OpenAI function calling
def get_computer_control_tool_definition() -> Dict:
    """
    Returns tool definition for computer control
    
    WARNING: This is a POWERFUL tool. Use with caution!
    """
    return {
        "type": "function",
        "function": {
            "name": "execute_computer_task",
            "description": (
                "Control the computer like a human using vision and mouse/keyboard. "
                "Can open applications, browse websites, search for information, "
                "fill forms, etc. Uses screenshots to see what's on screen and "
                "decides what to click/type next. "
                "\n\nWARNING: This is a powerful tool that controls your computer!"
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "task": {
                        "type": "string",
                        "description": (
                            "Detailed description of task to accomplish. "
                            "Example: 'Open Firefox, go to youtube.com, search for robotics tutorials"
                            " related to state estimation, and show me the top 3 results'"
                        )
                    },
                    "max_steps": {
                        "type": "integer",
                        "description": "Maximum number of actions to take (default 15)",
                        "default": 15
                    }
                },
                "required": ["task"]
            }
        }
    }


# Example usage
if __name__ == "__main__":
    import os
    from dotenv import load_dotenv
    
    load_dotenv()
    
    # Create agent
    agent = ComputerAgent(openai_api_key=os.getenv("OPENAI_API_KEY"))
    
    # Test task
    result = agent.execute_task(
        task="Open a web browser and navigate to google.com",
        confirm_each_action=True,  # Confirm each step
        save_screenshots=True
    )
    
    print(f"\n📊 Result: {result['status']}")
    print(f"Actions taken: {len(result['actions_taken'])}")
    for action in result['actions_taken']:
        print(f"  - {action}")