#!/usr/bin/env python3
"""
Fixed Optical Illusion Generator
Generate gradient variations for optical illusions with proper error handling
"""

import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import json
import math
from pathlib import Path

class FixedIllusionGenerator:
    """
    Generate optical illusions with parametric variations
    Fixed version with proper error handling and type conversions
    """
    
    def __init__(self, base_dir="/home/jgy/Unified_Illusion_Dataset/Synthetic_Illusions"):
        self.base_dir = Path(base_dir)
        self.image_size = (512, 512)
        self.gradient_count = 10  # Start with 10 for testing
        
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
                    color = max(0, min(255, int(128 * intensity)))
                    draw.rectangle([x, y, x + square_size, y + square_size], 
                                 fill=(color, color, color))
        
        # Add cylindrical shadow
        shadow = Image.new('RGBA', self.image_size, (0, 0, 0, 0))
        shadow_draw = ImageDraw.Draw(shadow)
        
        # Create gradient shadow
        center_x, center_y = self.image_size[0] // 2, self.image_size[1] // 2
        shadow_width = 120
        
        for i in range(shadow_width):
            alpha = max(0, min(255, int(shadow_opacity * 255 * (1 - i / shadow_width))))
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
        
        # Ensure parameters are valid integers
        line_length = max(100, min(300, int(line_length)))
        arrow_angle = max(15, min(60, float(arrow_angle)))
        arrow_size = max(20, min(60, int(arrow_size)))
        
        # Draw main horizontal lines
        line_start = center_x - line_length // 2
        line_end = center_x + line_length // 2
        
        # Top line with outward arrows
        draw.line([line_start, line_y1, line_end, line_y1], fill='black', width=3)
        
        # Arrow heads (outward)
        arrow_dx = arrow_size * math.cos(math.radians(arrow_angle))
        arrow_dy = arrow_size * math.sin(math.radians(arrow_angle))
        
        # Left arrow (outward)
        draw.line([line_start, line_y1, int(line_start - arrow_dx), int(line_y1 - arrow_dy)], fill='black', width=3)
        draw.line([line_start, line_y1, int(line_start - arrow_dx), int(line_y1 + arrow_dy)], fill='black', width=3)
        
        # Right arrow (outward)  
        draw.line([line_end, line_y1, int(line_end + arrow_dx), int(line_y1 - arrow_dy)], fill='black', width=3)
        draw.line([line_end, line_y1, int(line_end + arrow_dx), int(line_y1 + arrow_dy)], fill='black', width=3)
        
        # Bottom line with inward arrows
        draw.line([line_start, line_y2, line_end, line_y2], fill='black', width=3)
        
        # Left arrow (inward)
        draw.line([line_start, line_y2, int(line_start + arrow_dx), int(line_y2 - arrow_dy)], fill='black', width=3)
        draw.line([line_start, line_y2, int(line_start + arrow_dx), int(line_y2 + arrow_dy)], fill='black', width=3)
        
        # Right arrow (inward)
        draw.line([line_end, line_y2, int(line_end - arrow_dx), int(line_y2 - arrow_dy)], fill='black', width=3)
        draw.line([line_end, line_y2, int(line_end - arrow_dx), int(line_y2 + arrow_dy)], fill='black', width=3)
        
        return img
    
    def generate_hermann_grid_illusion(self, grid_size=50, line_width=10, contrast=1.0):
        """
        Generate Hermann grid illusion with proper type conversion
        Args:
            grid_size: Size of each grid square
            line_width: Width of grid lines
            contrast: Contrast level (0.1 to 2.0)
        """
        img = Image.new('RGB', self.image_size, 'white')
        draw = ImageDraw.Draw(img)
        
        # Ensure parameters are integers
        grid_size = max(30, min(80, int(grid_size)))
        line_width = max(5, min(20, int(line_width)))
        contrast = max(0.1, min(2.0, float(contrast)))
        
        # Draw black grid lines
        line_color = max(0, min(255, int(255 * (1 - contrast) if contrast <= 1.0 else 0)))
        
        # Vertical lines
        for x in range(0, self.image_size[0], grid_size):
            draw.rectangle([x, 0, x + line_width, self.image_size[1]], 
                         fill=(line_color, line_color, line_color))
        
        # Horizontal lines
        for y in range(0, self.image_size[1], grid_size):
            draw.rectangle([0, y, self.image_size[0], y + line_width], 
                         fill=(line_color, line_color, line_color))
        
        return img
    
    def generate_ebbinghaus_illusion(self, center_circle_size=40, surrounding_size=30, distance=80):
        """
        Generate Ebbinghaus illusion (two identical center circles with different surrounding circles)
        """
        img = Image.new('RGB', self.image_size, 'white')
        draw = ImageDraw.Draw(img)
        
        center_circle_size = max(20, min(60, int(center_circle_size)))
        surrounding_size = max(10, min(50, int(surrounding_size)))
        distance = max(60, min(120, int(distance)))
        
        # Left configuration - small surrounding circles
        left_center_x = self.image_size[0] // 4
        center_y = self.image_size[1] // 2
        
        # Draw central circle (left)
        draw.ellipse([left_center_x - center_circle_size//2, center_y - center_circle_size//2,
                     left_center_x + center_circle_size//2, center_y + center_circle_size//2],
                    fill='black')
        
        # Draw surrounding small circles (left)
        small_surround_size = surrounding_size // 2
        for angle in range(0, 360, 60):
            x = left_center_x + distance * math.cos(math.radians(angle))
            y = center_y + distance * math.sin(math.radians(angle))
            draw.ellipse([int(x - small_surround_size), int(y - small_surround_size),
                         int(x + small_surround_size), int(y + small_surround_size)],
                        fill='black')
        
        # Right configuration - large surrounding circles
        right_center_x = 3 * self.image_size[0] // 4
        
        # Draw central circle (right) - identical to left
        draw.ellipse([right_center_x - center_circle_size//2, center_y - center_circle_size//2,
                     right_center_x + center_circle_size//2, center_y + center_circle_size//2],
                    fill='black')
        
        # Draw surrounding large circles (right)
        large_surround_size = surrounding_size
        for angle in range(0, 360, 60):
            x = right_center_x + distance * math.cos(math.radians(angle))
            y = center_y + distance * math.sin(math.radians(angle))
            draw.ellipse([int(x - large_surround_size), int(y - large_surround_size),
                         int(x + large_surround_size), int(y + large_surround_size)],
                        fill='black')
        
        return img
    
    def generate_gradient_variations(self, illusion_name, generator_func, param_ranges):
        """
        Generate gradient variations for a specific illusion
        Args:
            illusion_name: Name of the illusion
            generator_func: Function to generate the illusion
            param_ranges: Dictionary of parameter ranges
        """
        illusion_dir = None
        
        # Find the illusion directory
        for category_dir in self.base_dir.iterdir():
            if category_dir.is_dir() and not category_dir.name.startswith('.') and not category_dir.name in ['metadata', 'scripts']:
                for potential_illusion_dir in category_dir.iterdir():
                    if potential_illusion_dir.is_dir() and illusion_name in potential_illusion_dir.name:
                        illusion_dir = potential_illusion_dir
                        break
                if illusion_dir:
                    break
        
        if not illusion_dir:
            print(f"Warning: Directory for {illusion_name} not found")
            return
        
        gradients_dir = illusion_dir / "gradients"
        gradients_dir.mkdir(exist_ok=True)
        
        print(f"Generating {self.gradient_count} variations for {illusion_name}...")
        
        successful_generations = 0
        for i in range(self.gradient_count):
            # Generate random parameters within ranges
            params = {}
            for param_name, (min_val, max_val) in param_ranges.items():
                # Use a more varied distribution
                if i == 0:
                    # First variation uses minimum values
                    params[param_name] = min_val
                elif i == self.gradient_count - 1:
                    # Last variation uses maximum values
                    params[param_name] = max_val
                else:
                    # Others use interpolation with some randomness
                    t = i / (self.gradient_count - 1)
                    noise = (np.random.random() - 0.5) * 0.2  # ±10% noise
                    t = max(0, min(1, t + noise))
                    params[param_name] = min_val + (max_val - min_val) * t
            
            # Generate image with current parameters
            try:
                img = generator_func(**params)
                
                # Save as PNG
                output_file = gradients_dir / f"gradient_{i:03d}.png"
                img.save(output_file)
                successful_generations += 1
                
                # Also save parameter info
                param_file = gradients_dir / f"gradient_{i:03d}_params.json"
                with open(param_file, 'w') as f:
                    json.dump(params, f, indent=2)
                
            except Exception as e:
                print(f"Error generating variation {i} for {illusion_name}: {e}")
        
        print(f"✓ Successfully generated {successful_generations}/{self.gradient_count} variations for {illusion_name}")
    
    def generate_sample_illusions(self):
        """Generate sample illusions for testing"""
        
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
            },
            "Ebbinghaus_Illusion": {
                "generator": self.generate_ebbinghaus_illusion,
                "params": {
                    "center_circle_size": (30, 50),
                    "surrounding_size": (20, 40),
                    "distance": (70, 100)
                }
            }
        }
        
        for illusion_name, config in illusion_configs.items():
            self.generate_gradient_variations(
                illusion_name,
                config["generator"],
                config["params"]
            )
        
        print(f"✓ All illusion variations generated successfully")
        
        # Generate summary
        total_images = 0
        for category_dir in self.base_dir.iterdir():
            if category_dir.is_dir() and not category_dir.name.startswith('.') and not category_dir.name in ['metadata', 'scripts']:
                for illusion_dir in category_dir.iterdir():
                    if illusion_dir.is_dir():
                        gradients_dir = illusion_dir / "gradients"
                        if gradients_dir.exists():
                            png_count = len(list(gradients_dir.glob("*.png")))
                            total_images += png_count
                            print(f"  {illusion_dir.name}: {png_count} images")
        
        print(f"\nTotal generated images: {total_images}")

def main():
    """Main execution function"""
    generator = FixedIllusionGenerator()
    generator.generate_sample_illusions()

if __name__ == "__main__":
    main()