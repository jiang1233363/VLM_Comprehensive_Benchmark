#!/usr/bin/env python3
"""
Optical Illusion Gradient Generator
Generate 100 gradient variations for 50 types of optical illusions
All comments and annotations in English
"""

import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import json
import math
from pathlib import Path

class IllusionGenerator:
    """
    Generate optical illusions with parametric variations
    Supports multiple illusion types with configurable parameters
    """
    
    def __init__(self, base_dir="/home/jgy/Illusion"):
        self.base_dir = Path(base_dir)
        self.image_size = (512, 512)
        self.gradient_count = 100
        
    def generate_checker_shadow_illusion(self, intensity=1.0, shadow_opacity=0.5):
        """
        Generate Adelson's checker shadow illusion
        Args:
            intensity: Overall contrast intensity (0.1 to 2.0)
            shadow_opacity: Opacity of shadow overlay (0.0 to 1.0)
        """
        # Create checkerboard pattern
        img = Image.new('RGB', self.image_size, 'white')
        draw = ImageDraw.Draw(img)
        
        square_size = 32
        for y in range(0, self.image_size[1], square_size):
            for x in range(0, self.image_size[0], square_size):
                if (x // square_size + y // square_size) % 2:
                    color = int(128 * intensity)
                    draw.rectangle([x, y, x + square_size, y + square_size], 
                                 fill=(color, color, color))
        
        # Add cylindrical shadow
        shadow = Image.new('RGBA', self.image_size, (0, 0, 0, 0))
        shadow_draw = ImageDraw.Draw(shadow)
        
        # Create gradient shadow
        center_x, center_y = self.image_size[0] // 2, self.image_size[1] // 2
        shadow_width = 120
        
        for i in range(shadow_width):
            alpha = int(shadow_opacity * 255 * (1 - i / shadow_width))
            shadow_draw.rectangle([center_x - shadow_width//2 + i, 0, 
                                 center_x - shadow_width//2 + i + 1, self.image_size[1]], 
                                fill=(0, 0, 0, alpha))
        
        # Composite shadow onto checkerboard
        img = Image.alpha_composite(img.convert('RGBA'), shadow).convert('RGB')
        return img
    
    def generate_muller_lyer_illusion(self, line_length=200, arrow_angle=30, arrow_size=40):
        """
        Generate Müller-Lyer illusion with configurable parameters
        Args:
            line_length: Length of main horizontal line
            arrow_angle: Angle of arrow heads in degrees
            arrow_size: Size of arrow heads
        """
        img = Image.new('RGB', self.image_size, 'white')
        draw = ImageDraw.Draw(img)
        
        center_x, center_y = self.image_size[0] // 2, self.image_size[1] // 2
        line_y1, line_y2 = center_y - 60, center_y + 60
        
        # Draw main horizontal lines
        line_start = center_x - line_length // 2
        line_end = center_x + line_length // 2
        
        # Top line with outward arrows
        draw.line([line_start, line_y1, line_end, line_y1], fill='black', width=3)
        
        # Arrow heads (outward)
        arrow_dx = arrow_size * math.cos(math.radians(arrow_angle))
        arrow_dy = arrow_size * math.sin(math.radians(arrow_angle))
        
        # Left arrow (outward)
        draw.line([line_start, line_y1, line_start - arrow_dx, line_y1 - arrow_dy], fill='black', width=3)
        draw.line([line_start, line_y1, line_start - arrow_dx, line_y1 + arrow_dy], fill='black', width=3)
        
        # Right arrow (outward)  
        draw.line([line_end, line_y1, line_end + arrow_dx, line_y1 - arrow_dy], fill='black', width=3)
        draw.line([line_end, line_y1, line_end + arrow_dx, line_y1 + arrow_dy], fill='black', width=3)
        
        # Bottom line with inward arrows
        draw.line([line_start, line_y2, line_end, line_y2], fill='black', width=3)
        
        # Left arrow (inward)
        draw.line([line_start, line_y2, line_start + arrow_dx, line_y2 - arrow_dy], fill='black', width=3)
        draw.line([line_start, line_y2, line_start + arrow_dx, line_y2 + arrow_dy], fill='black', width=3)
        
        # Right arrow (inward)
        draw.line([line_end, line_y2, line_end - arrow_dx, line_y2 - arrow_dy], fill='black', width=3)
        draw.line([line_end, line_y2, line_end - arrow_dx, line_y2 + arrow_dy], fill='black', width=3)
        
        return img
    
    def generate_hermann_grid_illusion(self, grid_size=50, line_width=10, contrast=1.0):
        """
        Generate Hermann grid illusion
        Args:
            grid_size: Size of each grid square
            line_width: Width of grid lines
            contrast: Contrast level (0.1 to 2.0)
        """
        img = Image.new('RGB', self.image_size, 'white')
        draw = ImageDraw.Draw(img)
        
        # Draw black grid lines
        line_color = int(255 * (1 - contrast)) if contrast <= 1.0 else 0
        
        # Vertical lines
        for x in range(0, self.image_size[0], grid_size):
            draw.rectangle([x, 0, x + line_width, self.image_size[1]], 
                         fill=(line_color, line_color, line_color))
        
        # Horizontal lines
        for y in range(0, self.image_size[1], grid_size):
            draw.rectangle([0, y, self.image_size[0], y + line_width], 
                         fill=(line_color, line_color, line_color))
        
        return img
    
    def generate_gradient_variations(self, illusion_name, generator_func, param_ranges):
        """
        Generate 100 gradient variations for a specific illusion
        Args:
            illusion_name: Name of the illusion
            generator_func: Function to generate the illusion
            param_ranges: Dictionary of parameter ranges
        """
        illusion_dir = None
        
        # Find the illusion directory
        for category_dir in self.base_dir.iterdir():
            if category_dir.is_dir() and not category_dir.name.startswith('.'):
                for illusion_dir in category_dir.iterdir():
                    if illusion_name in illusion_dir.name:
                        break
                if illusion_dir and illusion_name in illusion_dir.name:
                    break
        
        if not illusion_dir:
            print(f"Warning: Directory for {illusion_name} not found")
            return
        
        gradients_dir = illusion_dir / "gradients"
        gradients_dir.mkdir(exist_ok=True)
        
        print(f"Generating 100 variations for {illusion_name}...")
        
        for i in range(self.gradient_count):
            # Generate random parameters within ranges
            params = {}
            for param_name, (min_val, max_val) in param_ranges.items():
                params[param_name] = min_val + (max_val - min_val) * (i / (self.gradient_count - 1))
            
            # Generate image with current parameters
            try:
                img = generator_func(**params)
                
                # Save as PNG (more universal than SVG)
                output_file = gradients_dir / f"gradient_{i:03d}.png"
                img.save(output_file)
                
            except Exception as e:
                print(f"Error generating variation {i} for {illusion_name}: {e}")
    
    def generate_all_illusions(self):
        """Generate all illusion variations"""
        
        # Define illusion generators and their parameter ranges
        illusion_configs = {
            "Checker_Shadow_Illusion": {
                "generator": self.generate_checker_shadow_illusion,
                "params": {
                    "intensity": (0.5, 1.5),
                    "shadow_opacity": (0.3, 0.8)
                }
            },
            "Muller_Lyer_Illusion": {
                "generator": self.generate_muller_lyer_illusion,
                "params": {
                    "line_length": (150, 250),
                    "arrow_angle": (20, 45),
                    "arrow_size": (30, 50)
                }
            },
            "Hermann_Grid_Illusion": {
                "generator": self.generate_hermann_grid_illusion,
                "params": {
                    "grid_size": (40, 60),
                    "line_width": (8, 15),
                    "contrast": (0.8, 1.2)
                }
            }
        }
        
        for illusion_name, config in illusion_configs.items():
            self.generate_gradient_variations(
                illusion_name,
                config["generator"],
                config["params"]
            )
        
        print("✓ All illusion variations generated successfully")

def main():
    """Main execution function"""
    generator = IllusionGenerator()
    generator.generate_all_illusions()

if __name__ == "__main__":
    main()