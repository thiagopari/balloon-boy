"""
Screenshot Grid Injection
Draws coordinate grid onto screenshots (not screen overlay)
Much more reliable than transparent overlays on Wayland
"""
from PIL import Image, ImageDraw, ImageFont
import base64
from io import BytesIO

class ScreenshotGridInjector:
    """
    Injects coordinate grid into screenshots for AI vision
    
    The grid appears IN the screenshots the AI sees, but not on your actual screen.
    This avoids all the Wayland/X11 overlay complexity!
    """
    
    def __init__(
        self,
        grid_spacing: int = 100,
        color: str = "cyan",
        label_color: str = "yellow"
    ):
        """
        Args:
            grid_spacing: Distance between grid lines (pixels)
            color: Grid line color
            label_color: Color for coordinate labels
        """
        self.grid_spacing = grid_spacing
        self.color = color
        self.label_color = label_color
        
        # Try to load a font, fallback to default
        try:
            self.font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 12)
            self.font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
        except:
            self.font_small = ImageFont.load_default()
            self.font_large = ImageFont.load_default()
    
    def add_grid(self, screenshot: Image.Image) -> Image.Image:
        """
        Add coordinate grid to screenshot
        
        Args:
            screenshot: PIL Image
            
        Returns:
            Screenshot with grid overlay
        """
        # Create a copy to draw on
        img_with_grid = screenshot.copy()
        draw = ImageDraw.Draw(img_with_grid)
        
        width, height = img_with_grid.size
        
        # Draw vertical lines
        for x in range(0, width, self.grid_spacing):
            draw.line([(x, 0), (x, height)], fill=self.color, width=2)
            
            # Label at top
            if x > 0:
                # Draw background box for label
                label_text = str(x)
                bbox = draw.textbbox((0, 0), label_text, font=self.font_small)
                label_width = bbox[2] - bbox[0]
                label_height = bbox[3] - bbox[1]
                
                draw.rectangle(
                    [x - label_width//2 - 3, 5, 
                     x + label_width//2 + 3, 5 + label_height + 6],
                    fill='black',
                    outline=self.color
                )
                draw.text(
                    (x, 8),
                    label_text,
                    fill=self.label_color,
                    font=self.font_small,
                    anchor='mt'
                )
        
        # Draw horizontal lines
        for y in range(0, height, self.grid_spacing):
            draw.line([(0, y), (width, y)], fill=self.color, width=2)
            
            # Label at left
            if y > 0:
                label_text = str(y)
                bbox = draw.textbbox((0, 0), label_text, font=self.font_small)
                label_width = bbox[2] - bbox[0]
                label_height = bbox[3] - bbox[1]
                
                draw.rectangle(
                    [5, y - label_height//2 - 3,
                     5 + label_width + 6, y + label_height//2 + 3],
                    fill='black',
                    outline=self.color
                )
                draw.text(
                    (8, y),
                    label_text,
                    fill=self.label_color,
                    font=self.font_small,
                    anchor='lm'
                )
        
        # Draw major intersection labels (every 200px)
        major_spacing = self.grid_spacing * 2
        for x in range(major_spacing, width, major_spacing):
            for y in range(major_spacing, height, major_spacing):
                label_text = f"({x},{y})"
                bbox = draw.textbbox((0, 0), label_text, font=self.font_large)
                label_width = bbox[2] - bbox[0]
                label_height = bbox[3] - bbox[1]
                
                # Background box
                draw.rectangle(
                    [x - label_width//2 - 5, y - label_height//2 - 3,
                     x + label_width//2 + 5, y + label_height//2 + 3],
                    fill='black',
                    outline='yellow',
                    width=2
                )
                draw.text(
                    (x, y),
                    label_text,
                    fill=self.label_color,
                    font=self.font_large,
                    anchor='mm'
                )
        
        return img_with_grid
    
    def add_grid_and_encode(self, screenshot: Image.Image) -> str:
        """
        Add grid to screenshot and convert to base64
        
        Args:
            screenshot: PIL Image
            
        Returns:
            Base64 encoded image with grid
        """
        # Add grid
        img_with_grid = self.add_grid(screenshot)
        
        # Resize if too large (GPT-4o has limits)
        max_dimension = 2000
        if max(img_with_grid.size) > max_dimension:
            ratio = max_dimension / max(img_with_grid.size)
            new_size = tuple(int(dim * ratio) for dim in img_with_grid.size)
            img_with_grid = img_with_grid.resize(new_size, Image.LANCZOS)
        
        # Convert to base64
        buffered = BytesIO()
        img_with_grid.save(buffered, format="PNG")
        img_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
        
        return img_base64


# Test
if __name__ == "__main__":
    import pyautogui
    
    print("Testing Screenshot Grid Injection")
    print("Taking screenshot...")
    
    # Take screenshot
    screenshot = pyautogui.screenshot()
    print(f"  ✅ Screenshot: {screenshot.size}")
    
    # Add grid
    print("Adding coordinate grid...")
    injector = ScreenshotGridInjector(grid_spacing=100)
    screenshot_with_grid = injector.add_grid(screenshot)
    
    # Save for viewing
    output_path = "/tmp/screenshot_with_grid.png"
    screenshot_with_grid.save(output_path)
    
    print(f"  ✅ Grid added and saved to: {output_path}")
    print("\nView it with:")
    print(f"  xdg-open {output_path}")
    print("\nYou should see:")
    print("  - Cyan grid lines every 100 pixels")
    print("  - Yellow coordinate labels")
    print("  - Major intersections marked (200,200), (400,400), etc.")
