import pygame
import random
from core.settings import *

class Bomb:
    def __init__(self, x, y, image, explosion_image):
        self.x = x
        self.y = y
        self.image = image
        self.explosion_image = explosion_image
        
        # Physics
        self.vx = 0
        self.vy = 0
        self.radius = 35
        
        # State
        self.is_exploding = False
        self.explosion_timer = 0
        self.explosion_duration = 45
        self.explosion_radius = 0
        
        # Animation
        self.pulse_timer = 0
        self.pulse_speed = 0.1
    
    def update(self, gravity):
        """Update bomb position and state"""
        if not self.is_exploding:
            # Apply gravity
            self.vy += gravity
            self.x += self.vx
            self.y += self.vy
            
            # Update pulse animation
            self.pulse_timer += self.pulse_speed
            
            # Bounce off walls
            if self.x < self.radius:
                self.x = self.radius
                self.vx *= -0.8
            elif self.x > WIDTH - self.radius:
                self.x = WIDTH - self.radius
                self.vx *= -0.8
        else:
            # Update explosion
            self.explosion_timer += 1
            self.explosion_radius = min(150, self.explosion_timer * 3)
            
            # Create shockwave effect
            if self.explosion_timer % 3 == 0 and self.explosion_timer < 30:
                self.create_shockwave()
    
    def create_shockwave(self):
        """Create shockwave particles"""
        pass  # Could be extended for visual effects
    
    def explode(self):
        """Trigger explosion"""
        if not self.is_exploding:
            self.is_exploding = True
            self.explosion_timer = 0
            return True
        return False
    
    def draw(self, screen):
        """Draw bomb to screen"""
        if not self.is_exploding:
            # Draw bomb with pulse effect
            pulse_scale = 1.0 + 0.1 * abs(pygame.math.Vector2(1, 0).rotate(self.pulse_timer * 360).x)
            width = int(self.image.get_width() * pulse_scale)
            height = int(self.image.get_height() * pulse_scale)
            
            scaled_img = pygame.transform.scale(self.image, (width, height))
            rect = scaled_img.get_rect(center=(int(self.x), int(self.y)))
            screen.blit(scaled_img, rect)
            
            # Draw warning glow
            glow_size = int(self.radius * (1.2 + 0.1 * abs(pygame.math.Vector2(1, 0).rotate(self.pulse_timer * 180).x)))
            pygame.draw.circle(screen, (255, 50, 50, 100),
                             (int(self.x), int(self.y)),
                             glow_size, 2)
        else:
            # Draw explosion
            if self.explosion_timer < self.explosion_duration:
                # Main explosion
                explosion_scale = 1.0 + (self.explosion_timer / 10)
                width = int(self.explosion_image.get_width() * explosion_scale)
                height = int(self.explosion_image.get_height() * explosion_scale)
                
                scaled_explosion = pygame.transform.scale(self.explosion_image, (width, height))
                rect = scaled_explosion.get_rect(center=(int(self.x), int(self.y)))
                
                # Fade out
                alpha = max(0, 255 - (self.explosion_timer * 6))
                scaled_explosion.set_alpha(alpha)
                screen.blit(scaled_explosion, rect)
                
                # Shockwave ring
                ring_width = 5
                pygame.draw.circle(screen, (255, 200, 50, alpha),
                                 (int(self.x), int(self.y)),
                                 self.explosion_radius, ring_width)