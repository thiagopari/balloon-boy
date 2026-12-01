"""
Tool Manager for Balloon Boy
Manages all available tools and their execution
"""
from ddgs import DDGS
from datetime import datetime
from typing import Dict, Callable, List
import json
import os
from tools.web_fetch import WebFetchTool
from tools.resume_generator import ResumeGenerator
from tools.selenium_browser import BrowserController
import time
class ToolManager:
    """
    Central registry for all Balloon Boy's tools
    """
    
    def __init__(self):
        self.search = DDGS()
        self.tools = {}
        self.definitions = []
        
        # Initialize sub-components
        from tools.web_fetch import WebFetchTool
        self.fetcher = WebFetchTool()
        
        from tools.resume_generator import ResumeGenerator
        self.resume_gen = ResumeGenerator()
        
        # ADD THIS - Initialize Code Executor
        from tools.code_executor import CodeExecutor
        self.code_executor = CodeExecutor(timeout=60)
        
        # Lazy load
        self.browser = None
        self.computer_agent = None
        
        # Register tools
        self._register_builtin_tools()
    def _register_builtin_tools(self):
        """Register all built-in tools"""
        
        # Tool 1: Get current date
        self.register_tool(
            name="get_current_date",
            function=self._get_current_date,
            definition={
                "type": "function",
                "function": {
                    "name": "get_current_date",
                    "description": "Get the actual current date and time. Use when asked about today's date or current time.",
                    "parameters": {
                        "type": "object",
                        "properties": {},
                        "required": []
                    }
                }
            }
        )
        
        # Tool 2: Web search
        self.register_tool(
            name="web_search",
            function=self._web_search,
            definition={
                "type": "function",
                "function": {
                    "name": "web_search",
                    "description": "Search the internet for current information beyond October 2023 knowledge cutoff. Use for: news, weather, current events, recent info.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Search query"
                            },
                            "max_results": {
                                "type": "integer",
                                "description": "Number of results (1-5)",
                                "default": 3
                            }
                        },
                        "required": ["query"]
                    }
                }
            }
        )
        
        # Tool 3: News search
        self.register_tool(
            name="search_news",
            function=self._search_news,
            definition={
                "type": "function",
                "function": {
                    "name": "search_news",
                    "description": "Search for recent news articles about a topic.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "News search query"
                            },
                            "max_results": {
                                "type": "integer",
                                "description": "Number of articles (1-5)",
                                "default": 3
                            }
                        },
                        "required": ["query"]
                    }
                }
            }
        )
        
        # Tool 4: Fetch webpage content
        from tools.web_fetch import get_fetch_tool_definition
        
        self.register_tool(
            name="fetch_webpage",
            function=self._fetch_webpage,
            definition=get_fetch_tool_definition()
        )
        
        # Tool 5: Generate tailored resume
        self.register_tool(
            name="generate_tailored_resume",
            function=self._generate_resume,
            definition={
                "type": "function",
                "function": {
                    "name": "generate_tailored_resume",
                    "description": "Generate a tailored resume PDF for a job application. Analyzes job description, selects best matching projects, compiles to PDF in ~/resumes/",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "job_description": {
                                "type": "string",
                                "description": "Full job description text"
                            },
                            "company_name": {
                                "type": "string",
                                "description": "Company name (for filename)"
                            },
                            "position_name": {
                                "type": "string",
                                "description": "Position title (for filename)"
                            }
                        },
                        "required": ["job_description", "company_name", "position_name"]
                    }
                }
            }
        )
        
        # Tool 6: Computer control (conditional registration based on display availability)
        # Only register if we can potentially use it (has DISPLAY environment variable)
        if os.environ.get('DISPLAY'):
            # Even with DISPLAY, delay the import until first use
            self.register_tool(
                name="execute_computer_task",
                function=self._execute_computer_task,
                definition={
                    "type": "function",
                    "function": {
                        "name": "execute_computer_task",
                        "description": "Control computer using vision and mouse/keyboard. Use for desktop automation tasks that require GUI interaction.",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "task": {
                                    "type": "string",
                                    "description": "Task description"
                                },
                                "max_steps": {
                                    "type": "integer",
                                    "description": "Max actions (default 15)",
                                    "default": 15
                                }
                            },
                            "required": ["task"]
                        }
                    }
                }
            )
            print("     ✓ Computer control tool registered (will lazy-load when used)")
        else:
            print("     ⚠️  Computer control skipped (no DISPLAY - run in GUI session to enable)")

        # Tool: Navigate browser
        self.register_tool(
            name="browser_navigate",
            function=self._browser_navigate,
            definition={
                "type": "function",
                "function": {
                    "name": "browser_navigate",
                    "description": "Navigate browser to a URL. Opens Chrome automatically if not already open.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "url": {
                                "type": "string",
                                "description": "URL to visit (e.g., 'youtube.com', 'google.com')"
                            }
                        },
                        "required": ["url"]
                    }
                }
            }
        )
        
        # Tool: Search YouTube
        self.register_tool(
            name="browser_search_youtube",
            function=self._browser_search_youtube,
            definition={
                "type": "function",
                "function": {
                    "name": "browser_search_youtube",
                    "description": "Search YouTube for videos. Opens browser, navigates to YouTube, and searches.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "YouTube search query (e.g., 'Extended Kalman Filter tutorials')"
                            }
                        },
                        "required": ["query"]
                    }
                }
            }
        )

        # Tool: Adaptive Search
        from tools.code_executor import get_code_execution_tool_definition

        self.register_tool(
            name="execute_python_code",
            function=self._execute_code,
            definition=get_code_execution_tool_definition()
        )

        # After browser_search_youtube, add:
        self.register_tool(
            name="browser_search_web",
            function=self._browser_search_web,
            definition={
                "type": "function",
                "function": {
                    "name": "browser_search_web",
                    "description": "Search DuckDuckGo in browser for general web queries. No CAPTCHA issues! Use for: movies, restaurants, products, anything non-YouTube.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {"type": "string", "description": "Search query"}
                        },
                        "required": ["query"]
                    }
                }
            }
        )

    def _execute_code(self, code: str, description: str) -> str:
        """Execute AI-generated Python code"""
        print(f"\n  💻 EXECUTING AI-GENERATED CODE")
        print(f"  📋 Purpose: {description}")
        print(f"  📏 Code length: {len(code)} characters")
        print(f"  📝 First 100 chars: {code[:100]}")
        
        print(f"  🔄 About to call code_executor.execute_code()...")  # NEW
        
        try:
            result = self.code_executor.execute_code(code, description)
            print(f"  ✅ Executor returned!")  # NEW
        except Exception as e:
            print(f"  ❌ EXCEPTION: {e}")  # NEW
            import traceback
            traceback.print_exc()
            return f"❌ Executor exception: {e}"
        
        print(f"  📊 Result status: {result['status']}")  # NEW
        
        if result["status"] == "success":
            return f"✅ Code executed!\n\n{result['stdout']}"
        else:
            return f"❌ Error:\n{result.get('stderr', result.get('error'))}"
         
    def register_tool(self, name: str, function: Callable, definition: Dict):
        """Register a new tool"""
        self.tools[name] = function
        self.definitions.append(definition)
    
    def execute_tool(self, name: str, **kwargs) -> str:
        """Execute a tool by name"""
        if name not in self.tools:
            return f"Error: Unknown tool '{name}'"
        
        try:
            result = self.tools[name](**kwargs)
            return result
        except Exception as e:
            return f"Error executing {name}: {str(e)}"
    
    def get_tool_definitions(self) -> List[Dict]:
        """Get all tool definitions for OpenAI API"""
        return self.definitions    

    # ========== TOOL IMPLEMENTATIONS ==========
    
    def _get_current_date(self) -> str:
        """Get current date"""
        now = datetime.now()
        return now.strftime("%B %d, %Y at %I:%M %p")
    
    def _web_search(self, query: str, max_results: int = 3) -> str:
        """Search the web"""
        try:
            results = list(self.search.text(query, max_results=max_results))
            
            if not results:
                return "No results found."
            
            output = f"Search results for '{query}':\n\n"
            for i, r in enumerate(results, 1):
                output += f"{i}. {r.get('title', 'No title')}\n"
                output += f"   {r.get('body', 'No description')}\n"
                output += f"   URL: {r.get('href', 'No URL')}\n\n"
            
            return output
            
        except Exception as e:
            return f"Search failed: {str(e)}"
    
    def _search_news(self, query: str, max_results: int = 3) -> str:
        """Search for news"""
        try:
            results = list(self.search.news(query, max_results=max_results))
            
            if not results:
                return "No news found."
            
            output = f"News results for '{query}':\n\n"
            for i, r in enumerate(results, 1):
                output += f"{i}. {r.get('title', 'No title')}\n"
                output += f"   {r.get('body', 'No description')}\n"
                output += f"   Date: {r.get('date', 'Unknown')}\n"
                output += f"   URL: {r.get('url', 'No URL')}\n\n"
            
            return output
            
        except Exception as e:
            return f"News search failed: {str(e)}"
    
    def _fetch_webpage(self, url: str) -> str:
        """Fetch webpage content"""
        return self.fetcher.fetch_url(url)
    
    def _generate_resume(self, job_description: str, company_name: str, position_name: str) -> str:
        """Generate tailored resume"""
        try:
            result = self.resume_gen.generate_resume(job_description, company_name, position_name)
            
            if result["status"] == "success":
                projects = result['projects_used']
                return (
                    f"✅ Resume generated successfully!\n\n"
                    f"📄 PDF Location: {result['pdf_path']}\n\n"
                    f"Projects Selected:\n"
                    f"1. {self.resume_gen.projects.get(projects[0], {}).get('name', projects[0])}\n"
                    f"2. {self.resume_gen.projects.get(projects[1], {}).get('name', projects[1])}\n"
                    f"3. {self.resume_gen.projects.get(projects[2], {}).get('name', projects[2])}\n\n"
                    f"Bullet Variant: {result['variants'][0]}\n\n"
                    f"Selection Reasoning:\n{result['analysis']['reasoning']}"
                )
            else:
                return f"❌ Resume generation failed: {result.get('error', 'Unknown error')}"
                
        except Exception as e:
            return f"❌ Error generating resume: {str(e)}"
    
    def _execute_computer_task(self, task: str, max_steps: int = 15) -> str:
        """Execute computer control task (lazy loading)"""
        
        # Lazy initialization
        if self.computer_agent is None:
            print(f"\n🖥️  COMPUTER CONTROL REQUESTED")
            print(f"📋 Task: {task}")
            print(f"⚠️  This will control your mouse and keyboard!")
            print(f"  Initializing computer control...")
            
            try:
                from tools.computer_control import ComputerAgent
                self.computer_agent = ComputerAgent(
                    openai_api_key=os.getenv("OPENAI_API_KEY")
                )
            except Exception as e:
                return f"❌ Computer control unavailable: {e}\n\nMake sure PyAutoGUI and display access are working."
        
        # Execute task
        result = self.computer_agent.execute_task(
            task=task,
            confirm_each_action=True,
            save_screenshots=True
        )
        
        if result["status"] == "success":
            return (
                f"✅ Task completed successfully!\n\n"
                f"Actions taken: {len(result['actions_taken'])}\n"
                f"Screenshots: ~/balloon_boy_screenshots/\n\n"
                f"Steps:\n" + "\n".join(f"{i+1}. {a}" for i, a in enumerate(result['actions_taken']))
            )
        else:
            return f"❌ Task {result['status']}: {result.get('reason', result.get('error', 'Unknown'))}"
    def _browser_navigate(self, url: str) -> str:
        """Navigate browser to URL"""
        # Lazy initialization
        if self.browser is None:
            print("  🌐 Starting Chrome browser...")
            from tools.selenium_browser import BrowserController
            self.browser = BrowserController(browser="chrome", headless=False)
        
        result = self.browser.navigate(url)
        
        if result["status"] == "success":
            return f"✅ Navigated to {result['url']}\nPage title: {result['title']}"
        else:
            return f"❌ Navigation failed: {result.get('error')}"
    
    def _browser_search_youtube(self, query: str) -> str:
        """Search YouTube"""
        # Lazy initialization
        if self.browser is None:
            print("  🌐 Starting Chrome browser...")
            from tools.selenium_browser import BrowserController
            self.browser = BrowserController(browser="chrome", headless=False)
        
        print(f"  📺 Searching YouTube for: {query}")
        
        # Navigate to YouTube
        result = self.browser.navigate("youtube.com")
        if result["status"] != "success":
            return f"❌ Failed to open YouTube: {result.get('error')}"
        
        time.sleep(2)  # Let page load
        
        # Find search box and search
        try:
            result = self.browser.type_text("search_query", query, by="name", press_enter=True)
            
            if result["status"] == "success":
                time.sleep(2)  # Let results load
                return f"✅ YouTube search completed!\n\nSearch query: '{query}'\n\nChrome browser is open showing results."
            else:
                return f"❌ Search failed: {result.get('error')}"
        except Exception as e:
            return f"❌ Error during search: {e}"
    
    def _browser_search_web(self, query: str) -> str:
        """Search DuckDuckGo in browser (no CAPTCHA!)"""
        if self.browser is None:
            print("  🌐 Starting Chrome browser...")
            from tools.selenium_browser import BrowserController
            self.browser = BrowserController(browser="chrome", headless=False)
        
        print(f"  🔍 Searching DuckDuckGo for: {query}")
        
        # Navigate to DuckDuckGo
        result = self.browser.navigate("duckduckgo.com")
        if result["status"] != "success":
            return f"❌ Failed to open DuckDuckGo: {result.get('error')}"
        
        time.sleep(2)
        
        # DuckDuckGo search is simple - just the input with id='searchbox_input'
        try:
            result = self.browser.type_text("searchbox_input", query, by="id", press_enter=True)
            
            if result["status"] == "success":
                time.sleep(2)
                return f"✅ DuckDuckGo search completed!\n\nQuery: '{query}'\n\nChrome browser is open showing results."
            else:
                return f"❌ Search failed: {result.get('error')}"
        except Exception as e:
            return f"❌ Error: {e}"