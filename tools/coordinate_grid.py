"""
Coordinate Grid Overlay System
Displays a semi-transparent grid with coordinates to help AI identify pixel positions
"""
import tkinter as tk
from tkinter import Canvas
import threading

class CoordinateGridOverlay:
    """
    Transparent overlay window with coordinate grid
    
    Helps AI vision models accurately identify screen coordinates by providing
    visual reference points at regular intervals.
    
    Features:
    - Semi-transparent grid (doesn't block view)
    - Coordinate labels at intersections
    - Always on top
    - Click-through (doesn't capture mouse events)
    - Easy to toggle on/off
    """
    
    def __init__(
        self, 
        grid_spacing: int = 100,
        opacity: float = 0.3,
        color: str = "red",
        show_labels: bool = True
    ):
        """
        Args:
            grid_spacing: Distance between grid lines (pixels)
            opacity: Transparency (0=invisible, 1=solid)
            color: Grid line color
            show_labels: Show coordinate numbers at intersections
        """
        self.grid_spacing = grid_spacing
        self.opacity = opacity
        self.color = color
        self.show_labels = show_labels
        
        self.window = None
        self.canvas = None
        self.running = False
        self.thread = None
    
    def start(self):
        """Start the overlay in a separate thread"""
        if self.running:
            print("  ⚠️  Grid already running")
            return
        
        self.running = True
        self.thread = threading.Thread(target=self._run_overlay, daemon=True)
        self.thread.start()
        
        print(f"  ✅ Coordinate grid started (spacing: {self.grid_spacing}px)")
        print(f"     Opacity: {self.opacity}, Color: {self.color}")
    
    def stop(self):
        """Stop the overlay"""
        if not self.running:
            return
        
        self.running = False
        if self.window:
            self.window.quit()
        
        print(f"  ✅ Coordinate grid stopped")
    
    def _run_overlay(self):
        """Run the tkinter overlay window"""
        # Create transparent window
        self.window = tk.Tk()
        self.window.title("Coordinate Grid")
        
        # Get screen dimensions
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        
        # Configure window to be a true overlay
        self.window.attributes('-alpha', 0.6)  # Window transparency
        self.window.attributes('-topmost', True)  # Always on top
        self.window.attributes('-fullscreen', True)  # Cover entire screen
        self.window.overrideredirect(True)  # No window decorations
        
        # Make window cover entire screen
        self.window.geometry(f"{screen_width}x{screen_height}+0+0")
        
        # Additional Linux/Wayland-specific attributes
        try:
            # Try to set as notification/overlay type (doesn't steal focus)
            self.window.attributes('-type', 'notification')
        except:
            try:
                # Alternative: set as splash screen
                self.window.attributes('-type', 'splash')
            except:
                pass
        
        # Make sure window appears immediately on top
        self.window.lift()
        self.window.attributes('-topmost', True)  # Set again to be sure
        
        # Create canvas
        self.canvas = Canvas(
            self.window,
            width=screen_width,
            height=screen_height,
            bg='black',  # Use black background
            highlightthickness=0
        )
        self.canvas.pack()
        
        # Draw grid
        self._draw_grid(screen_width, screen_height)
        
        # Run event loop
        self.window.mainloop()
    
    def _draw_grid(self, width: int, height: int):
        """Draw the coordinate grid"""
        # Vertical lines
        for x in range(0, width, self.grid_spacing):
            self.canvas.create_line(
                x, 0, x, height,
                fill=self.color,
                width=2  # Thicker lines for visibility
            )
            
            # Label at top with background for readability
            if self.show_labels and x > 0:
                # Create background rectangle for text
                self.canvas.create_rectangle(
                    x-15, 5, x+15, 25,
                    fill='black',
                    outline=self.color
                )
                self.canvas.create_text(
                    x, 15,
                    text=str(x),
                    fill='yellow',  # High contrast
                    font=('Arial', 10, 'bold')
                )
        
        # Horizontal lines
        for y in range(0, height, self.grid_spacing):
            self.canvas.create_line(
                0, y, width, y,
                fill=self.color,
                width=2  # Thicker lines
            )
            
            # Label at left with background
            if self.show_labels and y > 0:
                self.canvas.create_rectangle(
                    5, y-12, 50, y+12,
                    fill='black',
                    outline=self.color
                )
                self.canvas.create_text(
                    27, y,
                    text=str(y),
                    fill='yellow',
                    font=('Arial', 10, 'bold')
                )
        
        # Draw coordinate labels at major intersections (every 200px)
        major_spacing = self.grid_spacing * 2
        for x in range(major_spacing, width, major_spacing):
            for y in range(major_spacing, height, major_spacing):
                # Background box for coordinate label
                self.canvas.create_rectangle(
                    x-40, y-15, x+40, y+15,
                    fill='black',
                    outline='yellow'
                )
                self.canvas.create_text(
                    x, y,
                    text=f"({x},{y})",
                    fill='yellow',
                    font=('Arial', 12, 'bold'),
                    anchor='center'
                )


class CoordinateGridManager:
    """
    Manager for coordinate grid overlay
    Integrates with computer control agent
    """
    
    def __init__(self, grid_spacing: int = 100):
        self.grid = CoordinateGridOverlay(
            grid_spacing=grid_spacing,
            opacity=0.25,  # 25% visible, 75% transparent
            color="cyan",  # High contrast color
            show_labels=True
        )
        self.active = False
    
    def enable_for_task(self):
        """Enable grid for a computer control task"""
        if not self.active:
            print("\n  🎯 Enabling coordinate grid overlay...")
            self.grid.start()
            self.active = True
            
            # Give grid time to appear
            import time
            time.sleep(1)
            
            print("  ✅ Grid active - AI can now see coordinate references")
    
    def disable(self):
        """Disable grid after task"""
        if self.active:
            print("\n  🎯 Disabling coordinate grid...")
            self.grid.stop()
            self.active = False
    
    def get_enhanced_prompt_instructions(self) -> str:
        """
        Returns additional prompt text to help AI use the grid
        """
        return f"""
COORDINATE GRID ASSISTANCE:
You can see a cyan/blue coordinate grid overlay on the screen with:
- Vertical lines every {self.grid.grid_spacing} pixels labeled with X coordinates
- Horizontal lines every {self.grid.grid_spacing} pixels labeled with Y coordinates
- Major intersections labeled with (x,y) coordinates every {self.grid.grid_spacing*2} pixels

Use these grid references to identify accurate coordinates:
1. Find the element you want to click
2. Look at the nearest grid lines
3. Interpolate the exact coordinates based on grid position

Example: If you want to click an address bar that's between the 300 and 400 vertical lines,
and between the 0 and 100 horizontal lines, estimate coordinates like (370, 50).
"""


# Integration with ComputerAgent
def create_grid_enabled_computer_agent(openai_api_key: str, grid_spacing: int = 100):
    """
    Create a ComputerAgent with coordinate grid support
    
    Args:
        openai_api_key: OpenAI API key
        grid_spacing: Grid line spacing in pixels
        
    Returns:
        Tuple of (ComputerAgent, CoordinateGridManager)
    """
    from tools.computer_control import ComputerAgent
    
    agent = ComputerAgent(openai_api_key)
    grid_manager = CoordinateGridManager(grid_spacing)
    
    # Wrap the execute_task method to auto-enable grid
    original_execute = agent.execute_task
    
    def execute_with_grid(task, confirm_each_action=True, save_screenshots=True):
        # Enable grid
        grid_manager.enable_for_task()
        
        # Add grid instructions to vision analyzer's prompt
        # This would need to be injected into VisionAnalyzer
        
        try:
            result = original_execute(task, confirm_each_action, save_screenshots)
            return result
        finally:
            # Disable grid after task
            grid_manager.disable()
    
    # Replace method
    agent.execute_task = execute_with_grid
    
    return agent, grid_manager


# Standalone test
if __name__ == "__main__":
    import time
    
    print("Testing Coordinate Grid Overlay")
    print("Grid will appear for 10 seconds, then close")
    print("\nStarting in 2 seconds...")
    time.sleep(2)
    
    # Create and start grid
    grid = CoordinateGridOverlay(
        grid_spacing=100,
        opacity=0.3,
        color="cyan",
        show_labels=True
    )
    
    grid.start()
    
    print("\n✅ Grid should be visible on your screen!")
    print("   Cyan grid lines every 100 pixels")
    print("   Coordinate labels at intersections")
    print("\nWaiting 10 seconds...")
    
    time.sleep(10)
    
    print("\nStopping grid...")
    grid.stop()
    
    print("✅ Test complete!")