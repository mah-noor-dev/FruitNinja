import pygame
from core.settings import *

class Button:
    def __init__(self, x, y, width, height, text, color=BLUE, hover_color=(100, 150, 255)):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.current_color = color
        self.is_hovered = False
        self.was_hovered = False  # To detect click
        self.clicked = False
        
        self.font = pygame.font.Font(None, 36)
        self.text_surf = self.font.render(text, True, WHITE)
        self.text_rect = self.text_surf.get_rect(center=self.rect.center)
    
    def update(self, mouse_pos, hand_pos=None):
        """Update button state and detect clicks"""
        self.is_hovered = False
        self.clicked = False
        
        # Check mouse hover
        if self.rect.collidepoint(mouse_pos):
            self.is_hovered = True
            # Check for mouse click
            if pygame.mouse.get_pressed()[0]:
                self.clicked = True
        
        # Check hand hover (if hand is near button)
        if hand_pos:
            hand_radius = 40  # Increased radius for easier selection
            distance = ((hand_pos[0] - self.rect.centerx)**2 + 
                       (hand_pos[1] - self.rect.centery)**2)**0.5
            
            if distance < hand_radius:
                self.is_hovered = True
                # Check for hand "click" (hand pauses over button)
                if not self.was_hovered:
                    # Hand just entered button area
                    self.was_hovered = True
                    self.hover_start_time = pygame.time.get_ticks()
                else:
                    # Hand has been hovering - check if long enough for "click"
                    hover_time = pygame.time.get_ticks() - self.hover_start_time
                    if hover_time > 1000:  # 1 second hover = click
                        self.clicked = True
                        self.hover_start_time = pygame.time.get_ticks()  # Reset timer
            else:
                self.was_hovered = False
        
        # Update color
        self.current_color = self.hover_color if self.is_hovered else self.color
        
        return self.clicked
    
    def draw(self, screen):
        """Draw button to screen"""
        # Draw button body
        pygame.draw.rect(screen, self.current_color, self.rect, border_radius=10)
        pygame.draw.rect(screen, WHITE, self.rect, 2, border_radius=10)
        
        # Draw text
        screen.blit(self.text_surf, self.text_rect)
        
        # Draw hand hover effect
        if self.is_hovered:
            # Pulsing glow effect
            pulse = (pygame.time.get_ticks() % 1000) / 1000
            glow_size = 10 + 5 * abs(pygame.math.Vector2(1, 0).rotate(pulse * 360).x)
            
            glow_surf = pygame.Surface((self.rect.width + int(glow_size*2), 
                                      self.rect.height + int(glow_size*2)), 
                                      pygame.SRCALPHA)
            pygame.draw.rect(glow_surf, (*self.current_color, 100), 
                           glow_surf.get_rect(), border_radius=15)
            screen.blit(glow_surf, (self.rect.x - glow_size, self.rect.y - glow_size))
            
            # Draw selection timer if hand is hovering
            if hasattr(self, 'hover_start_time'):
                hover_time = pygame.time.get_ticks() - self.hover_start_time
                if hover_time < 1000:
                    # Draw progress circle
                    progress = hover_time / 1000
                    radius = 15
                    center = (self.rect.centerx, self.rect.centery - 40)
                    
                    # Background circle
                    pygame.draw.circle(screen, (50, 50, 50), center, radius)
                    
                    # Progress arc
                    end_angle = 360 * progress
                    pygame.draw.arc(screen, GREEN, 
                                  (center[0]-radius, center[1]-radius, 
                                   radius*2, radius*2),
                                  0, end_angle * 3.14159/180, 3)