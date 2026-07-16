import pygame
from core.settings import *

class HUD:
    def __init__(self, game):
        self.game = game
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        
        # Load life icon
        try:
            from utils.loader import AssetLoader
            loader = AssetLoader()
            self.life_icon = loader.load_image("assets/images/ui/life.png")
            self.life_icon = pygame.transform.scale(self.life_icon, (30, 30))
        except:
            # Create placeholder
            self.life_icon = pygame.Surface((30, 30), pygame.SRCALPHA)
            pygame.draw.circle(self.life_icon, (255, 100, 100), (15, 15), 12)
            pygame.draw.circle(self.life_icon, (255, 50, 50), (15, 15), 12, 2)
    
    def draw(self, screen):
        """Draw heads-up display - MOVED LEFT to avoid camera"""
        # Draw score - LEFT SIDE
        score_text = self.font_large.render(f"Score: {self.game.score}", True, WHITE)
        screen.blit(score_text, (20, 20))
        
        # Draw lives - LEFT SIDE
        lives_text = self.font_medium.render("Lives:", True, WHITE)
        screen.blit(lives_text, (20, 80))
        
        for i in range(self.game.lives):
            screen.blit(self.life_icon, (120 + i * 35, 75))
        
        # Draw combo - CENTERED (but not over camera)
        if self.game.combo > 0:
            combo_text = self.font_large.render(f"COMBO x{self.game.combo}!", True, YELLOW)
            # Center in game area (not full screen)
            combo_x = (WIDTH - 340) // 2  # Center in game area, not camera area
            combo_rect = combo_text.get_rect(center=(combo_x, 40))
            
            # Add glow effect for high combos
            if self.game.combo >= 3:
                glow_surf = pygame.Surface((combo_rect.width + 20, combo_rect.height + 20), pygame.SRCALPHA)
                pygame.draw.rect(glow_surf, (255, 255, 0, 100), glow_surf.get_rect(), border_radius=10)
                screen.blit(glow_surf, (combo_rect.x - 10, combo_rect.y - 10))
            
            screen.blit(combo_text, combo_rect)
            
            # Draw combo timer bar
            if self.game.combo_timer > 0:
                bar_width = 200
                bar_height = 10
                bar_x = combo_x - bar_width // 2
                bar_y = 70
                
                # Background
                pygame.draw.rect(screen, (50, 50, 50), (bar_x, bar_y, bar_width, bar_height), border_radius=5)
                
                # Fill based on remaining time
                fill_width = int(bar_width * (1 - self.game.combo_timer / self.game.combo_timeout))
                if fill_width > 0:
                    color = YELLOW if self.game.combo >= 3 else GREEN
                    pygame.draw.rect(screen, color, (bar_x, bar_y, fill_width, bar_height), border_radius=5)
        
        # Draw misses - LEFT SIDE (moved from right)
        misses_text = self.font_medium.render(f"Misses: {self.game.misses}/{INITIAL_LIVES}", True, (255, 150, 150))
        screen.blit(misses_text, (20, 140))
        
        # Draw timer - LEFT SIDE (moved from right)
        minutes = self.game.game_time // (60 * FPS)
        seconds = (self.game.game_time // FPS) % 60
        time_text = self.font_small.render(f"Time: {minutes:02d}:{seconds:02d}", True, WHITE)
        screen.blit(time_text, (20, 180))
        
        # Draw hand indicator - BOTTOM LEFT (not on camera)
        if self.game.current_hand_pos:
            hand_text = self.font_small.render("Hand Tracking Active", True, GREEN)
            screen.blit(hand_text, (20, HEIGHT - 40))
        else:
            hand_text = self.font_small.render("No Hand Detected", True, RED)
            screen.blit(hand_text, (20, HEIGHT - 40))