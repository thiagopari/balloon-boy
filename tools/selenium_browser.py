"""
Selenium Browser Controller for AI-Driven Web Automation
Much more reliable than vision-based clicking!
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from typing import Dict, List, Optional
import time
import json

class BrowserController:
    """
    Selenium-based browser controller
    
    Gives AI access to:
    - Page structure (HTML elements)
    - Element attributes (id, class, text, type)
    - Page content and links
    - Forms and input fields
    
    AI can interact through:
    - Element selectors (ID, class, CSS, XPath)
    - No coordinate guessing needed!
    """
    
    def __init__(self, browser: str = "chrome", headless: bool = False):
        """
        Args:
            browser: "chrome" (ARM64 compatible) or "firefox" (x86_64 only)
            headless: Run without GUI (for server deployment)
        """
        self.browser_type = browser
        self.driver = None
        self.headless = headless
        
        print(f"  🌐 Initializing {browser.title()} browser...")
        self._start_browser()
    
    def _start_browser(self):
        """Start the browser - ARM64 compatible version"""
        if self.browser_type == "chrome":
            options = webdriver.ChromeOptions()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            
            if self.headless:
                options.add_argument("--headless")
            
            # Use system chromedriver
            service = Service('/usr/bin/chromedriver')
            self.driver = webdriver.Chrome(service=service, options=options)
            
        else:  # firefox (only works on x86_64)
            options = webdriver.FirefoxOptions()
            if self.headless:
                options.add_argument("--headless")
            self.driver = webdriver.Firefox(options=options)
        
        self.driver.set_page_load_timeout(30)
        print(f"     ✅ Browser started")
    
    def navigate(self, url: str) -> Dict:
        """
        Navigate to URL
        
        Args:
            url: URL to visit
            
        Returns:
            {"status": "success", "url": current_url, "title": page_title}
        """
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        try:
            self.driver.get(url)
            time.sleep(1)  # Let page load
            
            return {
                "status": "success",
                "url": self.driver.current_url,
                "title": self.driver.title
            }
        except Exception as e:
            return {
                "status": "failed",
                "error": str(e)
            }
    
    def get_page_structure(self, max_elements: int = 20) -> Dict:
        """
        Get simplified page structure for AI analysis
        
        Returns:
            {
                "url": current URL,
                "title": page title,
                "input_fields": [...],
                "buttons": [...],
                "links": [...],
                "text_content": "..."
            }
        """
        try:
            structure = {
                "url": self.driver.current_url,
                "title": self.driver.title,
                "input_fields": [],
                "buttons": [],
                "links": [],
                "searchable_elements": []
            }
            
            # Find input fields
            inputs = self.driver.find_elements(By.TAG_NAME, "input")[:max_elements]
            for inp in inputs:
                try:
                    structure["input_fields"].append({
                        "type": inp.get_attribute("type"),
                        "name": inp.get_attribute("name"),
                        "id": inp.get_attribute("id"),
                        "placeholder": inp.get_attribute("placeholder"),
                        "value": inp.get_attribute("value"),
                        "class": inp.get_attribute("class")
                    })
                except:
                    continue
            
            # Find textareas
            textareas = self.driver.find_elements(By.TAG_NAME, "textarea")[:5]
            for ta in textareas:
                try:
                    structure["input_fields"].append({
                        "type": "textarea",
                        "name": ta.get_attribute("name"),
                        "id": ta.get_attribute("id"),
                        "placeholder": ta.get_attribute("placeholder")
                    })
                except:
                    continue
            
            # Find buttons
            buttons = self.driver.find_elements(By.TAG_NAME, "button")[:max_elements]
            for btn in buttons:
                try:
                    text = btn.text or btn.get_attribute("aria-label") or ""
                    if text:  # Only include buttons with text
                        structure["buttons"].append({
                            "text": text[:50],  # Truncate long text
                            "id": btn.get_attribute("id"),
                            "class": btn.get_attribute("class")
                        })
                except:
                    continue
            
            # Find search-related elements (common pattern)
            search_selectors = [
                "input[name*='search']",
                "input[name*='q']",
                "input[id*='search']",
                "input[placeholder*='Search']",
                "input[placeholder*='search']"
            ]
            
            for selector in search_selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for elem in elements[:3]:
                        structure["searchable_elements"].append({
                            "selector": selector,
                            "name": elem.get_attribute("name"),
                            "id": elem.get_attribute("id"),
                            "placeholder": elem.get_attribute("placeholder")
                        })
                except:
                    continue
            
            # Get main links
            links = self.driver.find_elements(By.TAG_NAME, "a")[:max_elements]
            for link in links:
                try:
                    text = link.text.strip()
                    href = link.get_attribute("href")
                    if text and href:  # Only include links with text and href
                        structure["links"].append({
                            "text": text[:50],
                            "href": href[:100]
                        })
                except:
                    continue
            
            return structure
            
        except Exception as e:
            return {
                "status": "error",
                "error": str(e)
            }
    
    def click_element(self, selector: str, by: str = "css") -> Dict:
        """
        Click an element
        
        Args:
            selector: Element selector
            by: Selection method - "css", "id", "name", "xpath", "link_text"
            
        Returns:
            {"status": "success"} or {"status": "failed", "error": ...}
        """
        by_map = {
            "css": By.CSS_SELECTOR,
            "id": By.ID,
            "name": By.NAME,
            "xpath": By.XPATH,
            "link_text": By.LINK_TEXT,
            "partial_link": By.PARTIAL_LINK_TEXT
        }
        
        try:
            element = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((by_map[by], selector))
            )
            element.click()
            time.sleep(0.5)
            
            return {"status": "success"}
        except Exception as e:
            return {"status": "failed", "error": str(e)}
    
    def type_text(self, selector: str, text: str, by: str = "css", press_enter: bool = False) -> Dict:
        """
        Type text into an element
        
        Args:
            selector: Element selector
            text: Text to type
            by: Selection method
            press_enter: Press Enter after typing
            
        Returns:
            Result dict
        """
        by_map = {
            "css": By.CSS_SELECTOR,
            "id": By.ID,
            "name": By.NAME,
            "xpath": By.XPATH
        }
        
        try:
            element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((by_map[by], selector))
            )
            
            element.clear()  # Clear existing text
            element.send_keys(text)
            
            if press_enter:
                element.send_keys(Keys.RETURN)
            
            time.sleep(0.5)
            
            return {"status": "success"}
        except Exception as e:
            return {"status": "failed", "error": str(e)}
    
    def execute_script(self, script: str) -> Dict:
        """
        Execute JavaScript on the page
        
        Args:
            script: JavaScript code
            
        Returns:
            {"status": "success", "result": script_return_value}
        """
        try:
            result = self.driver.execute_script(script)
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "failed", "error": str(e)}
    
    def scroll(self, direction: str = "down", amount: int = 300):
        """
        Scroll the page
        
        Args:
            direction: "up" or "down"
            amount: Pixels to scroll
        """
        scroll_amount = amount if direction == "down" else -amount
        self.driver.execute_script(f"window.scrollBy(0, {scroll_amount})")
        time.sleep(0.3)
        
        return {"status": "success"}
    
    def get_page_text(self) -> str:
        """Get all visible text from page"""
        try:
            return self.driver.find_element(By.TAG_NAME, "body").text
        except:
            return ""
    
    def take_screenshot(self, filepath: Optional[str] = None) -> str:
        """
        Take screenshot (still useful for debugging)
        
        Args:
            filepath: Where to save
            
        Returns:
            Filepath where screenshot was saved
        """
        if not filepath:
            filepath = f"/tmp/browser_screenshot_{int(time.time())}.png"
        
        self.driver.save_screenshot(filepath)
        return filepath
    
    def close(self):
        """Close the browser"""
        if self.driver:
            self.driver.quit()
            print("     ✅ Browser closed")


# Tool definitions for OpenAI function calling
def get_selenium_tools() -> List[Dict]:
    """
    Get all Selenium browser tool definitions
    
    These are MUCH better than vision-based control for web tasks!
    """
    return [
        {
            "type": "function",
            "function": {
                "name": "browser_navigate",
                "description": "Navigate browser to a URL. Use this to open websites.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "url": {
                            "type": "string",
                            "description": "URL to visit (e.g., 'youtube.com', 'https://google.com')"
                        }
                    },
                    "required": ["url"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "browser_analyze_page",
                "description": "Analyze the current webpage structure to see available elements (search boxes, buttons, links, input fields). Use this to understand what's on the page before interacting.",
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "browser_type_in_search",
                "description": "Find and type into a search box on the current page. Automatically detects search inputs.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "Search query to type"
                        },
                        "submit": {
                            "type": "boolean",
                            "description": "Press Enter after typing (default: true)",
                            "default": True
                        }
                    },
                    "required": ["query"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "browser_click_element",
                "description": "Click an element by its selector (ID, name, CSS class, or link text).",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "selector": {
                            "type": "string",
                            "description": "Element selector (e.g., '#search-button', 'name=q', 'link:Watch Video')"
                        },
                        "by": {
                            "type": "string",
                            "enum": ["css", "id", "name", "link_text"],
                            "description": "How to find element",
                            "default": "css"
                        }
                    },
                    "required": ["selector"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "browser_extract_info",
                "description": "Extract text content or data from the current page. Use to read results, get video titles, article content, etc.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "what": {
                            "type": "string",
                            "description": "What to extract (e.g., 'video titles', 'article content', 'all links')"
                        }
                    },
                    "required": ["what"]
                }
            }
        }
    ]


# Example usage
if __name__ == "__main__":
    print("Testing Selenium Browser Controller\n")
    
    # Initialize browser (Chrome works on ARM64!)
    browser = BrowserController(browser="chrome", headless=False)
    
    # Navigate to YouTube
    print("1. Navigating to YouTube...")
    result = browser.navigate("youtube.com")
    print(f"   Status: {result['status']}")
    print(f"   Title: {result['title']}")
    
    # Analyze page
    print("\n2. Analyzing page structure...")
    structure = browser.get_page_structure()
    
    print(f"   Found {len(structure['input_fields'])} input fields")
    print(f"   Found {len(structure['buttons'])} buttons")
    print(f"   Found {len(structure['searchable_elements'])} search elements")
    
    # Show search elements
    if structure['searchable_elements']:
        print("\n   Search elements found:")
        for elem in structure['searchable_elements']:
            print(f"     - {elem}")
    
    # Search for something
    print("\n3. Searching for 'Extended Kalman Filter tutorials'...")
    
    # Find search box
    search_input = None
    for elem in structure['searchable_elements']:
        if elem.get('name') or elem.get('id'):
            search_input = elem
            break
    
    if search_input:
        if search_input.get('name'):
            browser.type_text(search_input['name'], "Extended Kalman Filter tutorials", by="name", press_enter=True)
        elif search_input.get('id'):
            browser.type_text(search_input['id'], "Extended Kalman Filter tutorials", by="id", press_enter=True)
        
        time.sleep(2)
        print(f"   ✅ Search submitted!")
        print(f"   Current URL: {browser.driver.current_url}")
    
    # Wait to see results
    print("\nBrowser will close in 5 seconds...")
    time.sleep(5)
    
    # Close
    browser.close()
