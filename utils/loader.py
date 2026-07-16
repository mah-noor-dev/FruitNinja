import pygame
import os
import math

class AssetLoader:
    def __init__(self):
        self.image_cache = {}
        self.sound_cache = {}
        self.font_cache = {}
    
    def load_image(self, path, alpha=True, target_size=(60, 60)):
        """Load an image with caching AND AUTOMATIC SCALING"""
        cache_key = f"{path}_{target_size[0]}_{target_size[1]}"
        
        if cache_key in self.image_cache:
            return self.image_cache[cache_key]
        
        try:
            if os.path.exists(path):
                if alpha:
                    image = pygame.image.load(path).convert_alpha()
                else:
                    image = pygame.image.load(path).convert()
                
                # CHECK if image needs scaling (if it's too big)
                original_size = image.get_size()
                
                # If image is significantly larger than target size, scale it down
                if original_size[0] > target_size[0] * 1.5 or original_size[1] > target_size[1] * 1.5:
                    # Calculate scale factor while maintaining aspect ratio
                    scale_factor = min(
                        target_size[0] / original_size[0],
                        target_size[1] / original_size[1]
                    )
                    new_width = int(original_size[0] * scale_factor)
                    new_height = int(original_size[1] * scale_factor)
                    
                    # Scale the image
                    image = pygame.transform.smoothscale(image, (new_width, new_height))
                    
                    print(f"✅ Scaled: {os.path.basename(path)}")
                    print(f"   From: {original_size} to {(new_width, new_height)}")
                    print(f"   Scale factor: {scale_factor:.2f}")
                else:
                    print(f"✅ Loaded: {os.path.basename(path)} at {original_size}")
                
                self.image_cache[cache_key] = image
                return image
        except Exception as e:
            print(f"❌ Error loading {path}: {e}")
        
        # Create placeholder if image doesn't exist
        return self.create_fruit_placeholder(target_size)
    
    def create_fruit_placeholder(self, size=(60, 60)):
        """Create a simple fruit placeholder"""
        surf = pygame.Surface(size, pygame.SRCALPHA)
        # Draw a simple colored circle
        pygame.draw.circle(surf, (255, 100, 100), 
                         (size[0]//2, size[1]//2), 
                         min(size)//2 - 5)
        pygame.draw.circle(surf, (255, 50, 50), 
                         (size[0]//2, size[1]//2), 
                         min(size)//2 - 5, 2)
        return surf
    
    def load_sound(self, path):
        """Load a sound with caching"""
        if path in self.sound_cache:
            return self.sound_cache[path]
        
        try:
            if os.path.exists(path):
                sound = pygame.mixer.Sound(path)
                self.sound_cache[path] = sound
                return sound
        except Exception as e:
            print(f"Info: Creating silent sound for {path}")
        
        # Create silent sound
        import numpy as np
        
        sample_rate = 44100
        duration = 0.1
        n_samples = int(sample_rate * duration)
        samples = np.zeros(n_samples, dtype=np.int16)
        
        sound = pygame.mixer.Sound(buffer=samples.tobytes())
        self.sound_cache[path] = sound
        return sound
    
    def load_font(self, path, size):
        """Load a font with caching"""
        cache_key = f"{path}_{size}"
        if cache_key in self.font_cache:
            return self.font_cache[cache_key]
        
        try:
            if os.path.exists(path):
                font = pygame.font.Font(path, size)
                self.font_cache[cache_key] = font
                return font
        except:
            pass
        
        # Use default font
        font = pygame.font.Font(None, size)
        self.font_cache[cache_key] = font
        return font
    
    def load_all_images_from_folder(self, folder_path, alpha=True, target_size=(60, 60)):
        """Load all images from a folder with automatic scaling"""
        images = {}
        
        if not os.path.exists(folder_path):
            print(f"Warning: Folder {folder_path} does not exist")
            return images
        
        for filename in os.listdir(folder_path):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
                filepath = os.path.join(folder_path, filename)
                name = os.path.splitext(filename)[0]
                images[name] = self.load_image(filepath, alpha, target_size)
        
        return images
    
    def clear_cache(self):
        """Clear all cached assets"""
        self.image_cache.clear()
        self.sound_cache.clear()
        self.font_cache.clear()
    
    def resize_image(self, image, target_size=(60, 60)):
        """Resize an image to target size"""
        return pygame.transform.smoothscale(image, target_size)