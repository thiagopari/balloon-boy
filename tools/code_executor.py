"""
Code Execution Tool - AI Writes and Runs Python Code
Enables dynamic problem-solving through code generation
"""
import subprocess
import tempfile
import os
from pathlib import Path
from typing import Dict, Optional
import time

class CodeExecutor:
    """
    Safe Python code execution environment
    
    Enables AI to:
    - Write Python scripts dynamically
    - Execute them with timeout/safety limits
    - Return results for further processing
    
    Safety Features:
    - 30-second timeout
    - Working directory isolated to /tmp
    - No shell=True (prevents command injection)
    - Captures stdout/stderr
    """
    
    def __init__(self, timeout: int = 30, working_dir: str = "/tmp/balloon_boy_code"):
        """
        Args:
            timeout: Max execution time (seconds)
            working_dir: Where to save/run code
        """
        self.timeout = timeout
        self.working_dir = Path(working_dir)
        self.working_dir.mkdir(exist_ok=True)
        
        print(f"  💻 Code executor initialized")
        print(f"     Timeout: {timeout}s")
        print(f"     Working directory: {working_dir}")
    
    def execute_code(
        self,
        code: str,
        description: str = "Generated code",
        save_file: bool = True
    ) -> Dict:
        """
        Execute Python code
        
        Args:
            code: Python code to execute
            description: What this code does (for logging)
            save_file: Save code to file for debugging
            
        Returns:
            {
                "status": "success" | "error" | "timeout",
                "stdout": "...",
                "stderr": "...",
                "code_file": "path/to/saved/code.py",
                "execution_time": seconds
            }
        """
        print(f"\n  💻 Executing code: {description}")
        
        # Create temporary file
        timestamp = int(time.time())
        code_file = self.working_dir / f"script_{timestamp}.py"
        
        # Write code to file
        with open(code_file, 'w') as f:
            f.write(code)
        
        print(f"     📝 Saved to: {code_file}")
        
        # Execute with timeout
        start_time = time.time()
        
        try:
            result = subprocess.run(
                ["python3", str(code_file)],
                capture_output=True,
                text=True,
                timeout=self.timeout,
                cwd=self.working_dir
            )
            
            execution_time = time.time() - start_time
            
            # Check return code
            if result.returncode == 0:
                print(f"     ✅ Success ({execution_time:.2f}s)")
                
                return {
                    "status": "success",
                    "stdout": result.stdout,
                    "stderr": result.stderr,
                    "code_file": str(code_file),
                    "execution_time": execution_time
                }
            else:
                print(f"     ❌ Error (exit code {result.returncode})")
                
                return {
                    "status": "error",
                    "stdout": result.stdout,
                    "stderr": result.stderr,
                    "code_file": str(code_file),
                    "execution_time": execution_time,
                    "return_code": result.returncode
                }
                
        except subprocess.TimeoutExpired:
            print(f"     ⏱️  Timeout after {self.timeout}s")
            
            return {
                "status": "timeout",
                "error": f"Execution exceeded {self.timeout} second timeout",
                "code_file": str(code_file)
            }
            
        except Exception as e:
            print(f"     ❌ Execution failed: {e}")
            
            return {
                "status": "error",
                "error": str(e),
                "code_file": str(code_file)
            }
    
    def execute_selenium_task(self, task_description: str, code: str) -> Dict:
        """
        Execute a Selenium automation task
        
        Args:
            task_description: What the code should do
            code: Selenium Python code
            
        Returns:
            Execution result
        """
        # Prepend common imports if not present
        if "from selenium import webdriver" not in code:
            imports = """from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

"""
            code = imports + code
        
        return self.execute_code(code, description=task_description)
    
    def list_generated_scripts(self) -> list:
        """List all generated scripts"""
        scripts = sorted(self.working_dir.glob("script_*.py"))
        return [s.name for s in scripts]
    
    def cleanup_old_scripts(self, keep_recent: int = 10):
        """Clean up old generated scripts, keep N most recent"""
        scripts = sorted(self.working_dir.glob("script_*.py"))
        
        if len(scripts) > keep_recent:
            for script in scripts[:-keep_recent]:
                script.unlink()
                print(f"     🗑️  Cleaned up: {script.name}")


# Tool definition for OpenAI function calling
def get_code_execution_tool_definition() -> Dict:
    """
    Returns tool definition for code execution
    
    This is VERY powerful - AI can write and run code!
    """
    return {
        "type": "function",
        "function": {
            "name": "execute_python_code",
            "description": (
                "Write and execute Python code to solve problems dynamically.\n\n"
                "FOR SELENIUM TASKS: Copy this EXACT working example and modify only the task-specific parts:\n\n"
                "WORKING EXAMPLE (YouTube search):\n"
                "from selenium import webdriver\n"
                "from selenium.webdriver.chrome.service import Service\n"
                "from selenium.webdriver.chrome.options import Options\n"
                "from selenium.webdriver.common.by import By\n"
                "from selenium.webdriver.common.keys import Keys\n"
                "import time\n\n"
                "options = Options()\n"
                "options.add_argument('--no-sandbox')\n"
                "options.add_argument('--disable-dev-shm-usage')\n"
                "service = Service('/usr/bin/chromedriver')\n"
                "driver = webdriver.Chrome(service=service, options=options)\n\n"
                "driver.get('https://youtube.com')\n"
                "time.sleep(2)\n"
                "search_box = driver.find_element(By.NAME, 'search_query')\n"
                "search_box.send_keys('YOUR_QUERY_HERE')\n"
                "    search_box.send_keys(Keys.RETURN)\n"
                "    time.sleep(3)\n"
                "    titles = driver.find_elements(By.XPATH, '//*[@id=\"video-title\"]')\n"
                "    for i, title in enumerate(titles[:5], 1):\n"
                "        if title.text:\n"
                "            print(f'{i}. {title.text}')\n"
                "print('\\nBrowser will stay open - close manually when done')\n"
                "time.sleep(999999)  # Keep script running so browser stays open\n\n"
                "# Do NOT include driver.quit() - browser stays open for manual exploration\n"
                "CRITICAL: Use Service('/usr/bin/chromedriver') EXACTLY. Add time.sleep(999999) at end to keep browser open."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "code": {
                        "type": "string",
                        "description": (
                            "Complete Python code to execute. "
                            "For Selenium: Use the Chrome setup shown in tool description. "
                            "Use print() for output."
                        )
                    },
                    "description": {
                        "type": "string",
                        "description": "What this code does (for logging)"
                    }
                },
                "required": ["code", "description"]
            }
        }
    }


# Example usage
if __name__ == "__main__":
    executor = CodeExecutor()
    
    # Test 1: Simple code
    print("\n=== Test 1: Simple Calculation ===")
    result = executor.execute_code(
        code="""
import math

result = math.sqrt(144)
print(f"Square root of 144 is: {result}")
""",
        description="Calculate square root"
    )
    
    print(f"Status: {result['status']}")
    print(f"Output: {result['stdout']}")
    
    # Test 2: Selenium YouTube search
    print("\n=== Test 2: Selenium YouTube Search ===")
    selenium_code = """
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Setup Chrome
options = Options()
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
service = Service('/usr/bin/chromedriver')
driver = webdriver.Chrome(service=service, options=options)

try:
    # Navigate
    print("Opening YouTube...")
    driver.get("https://youtube.com")
    time.sleep(3)
    
    # Search
    print("Searching for EKF tutorials...")
    search_box = driver.find_element(By.NAME, "search_query")
    search_box.send_keys("Extended Kalman Filter tutorials")
    search_box.send_keys(Keys.RETURN)
    
    time.sleep(3)
    print("Search complete!")
    
    # Get video titles
    titles = driver.find_elements(By.ID, "video-title")[:5]
    print("\\nTop 5 results:")
    for i, title in enumerate(titles, 1):
        print(f"{i}. {title.get_attribute('title')}")
    
    time.sleep(5)  # Keep browser open
    
finally:
    driver.quit()
"""
    
    result = executor.execute_selenium_task(
        "YouTube search for EKF tutorials",
        selenium_code
    )
    
    print(f"Status: {result['status']}")
    print(f"Output:\n{result['stdout']}")