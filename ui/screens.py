import pygame
from core.settings import *
from core.state import GameState, GameMode
from ui.button import Button

class StartScreen:
    def __init__(self, game):
        self.game = game
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        
        # Load logo
        try:
            from utils.loader import AssetLoader
            loader = AssetLoader()
            self.logo = loader.load_image("assets/images/ui/logo.png")
            self.logo = pygame.transform.scale(self.logo, (400, 150))
        except:
            # Create placeholder logo
            self.logo = pygame.Surface((400, 150), pygame.SRCALPHA)
            pygame.draw.rect(self.logo, BLUE, (0, 0, 400, 150), border_radius=20)
            text = self.font_large.render("FRUIT NINJA", True, WHITE)
            self.logo.blit(text, (200 - text.get_width()//2, 75 - text.get_height()//2))
        
        # Create buttons
        button_width = 200
        button_height = 50
        center_x = WIDTH // 2
        
        self.start_button = Button(
            center_x - button_width // 2, 300,
            button_width, button_height,
            "START GAME", GREEN
        )
        
        self.mode_buttons = [
            Button(center_x - 320, 380, 200, 40, "CLASSIC", BLUE),
            Button(center_x - 100, 380, 200, 40, "ARCADE", PURPLE),
            Button(center_x + 120, 380, 200, 40, "ZEN", ORANGE)
        ]
        
        self.quit_button = Button(
            center_x - button_width // 2, 450,
            button_width, button_height,
            "QUIT", RED
        )
    
    def update(self, mouse_pos, hand_pos):
        """Update start screen with both mouse and hand control"""
        
        # Update buttons with both mouse and hand
        start_clicked = self.start_button.update(mouse_pos, hand_pos)
        quit_clicked = self.quit_button.update(mouse_pos, hand_pos)
        
        # Update mode buttons
        for i, button in enumerate(self.mode_buttons):
            button_clicked = button.update(mouse_pos, hand_pos)
            if button_clicked:
                modes = [GameMode.CLASSIC, GameMode.ARCADE, GameMode.ZEN]
                self.game.mode = modes[i]
        
        # Handle button clicks
        if start_clicked:
            self.game.state = GameState.PLAYING
            self.game.reset()
        
        if quit_clicked:
            pygame.event.post(pygame.event.Event(pygame.QUIT))
    
    def draw(self, screen):
        """Draw start screen"""
        # Draw logo
        screen.blit(self.logo, (WIDTH//2 - 200, 80))
        
        # Draw buttons
        self.start_button.draw(screen)
        for button in self.mode_buttons:
            button.draw(screen)
        self.quit_button.draw(screen)
        
        # Draw instructions
        instructions = [
            "INSTRUCTIONS:",
            "1. Show your hand to the webcam",
            "2. Move your index finger to control the cursor",
            "3. Swipe through fruits to slice them",
            "4. Avoid bombs!",
            "5. Don't let fruits fall off the screen",
            "",
            "CONTROLS:",
            "- Mouse: Click buttons",
            "- Hand: Hover over buttons for 1 second",
            "- Space: Restart game over screen"
        ]
        
        for i, line in enumerate(instructions):
            if i == 0 or i == 7:
                color = YELLOW
            else:
                color = WHITE
            text = self.font_small.render(line, True, color)
            screen.blit(text, (WIDTH//2 - text.get_width()//2, 500 + i * 25))
        
        # Draw current mode
        mode_text = self.font_medium.render(f"Mode: {self.game.mode.value.upper()}", True, WHITE)
        screen.blit(mode_text, (WIDTH//2 - mode_text.get_width()//2, 250))

class GameOverScreen:
    def __init__(self, game):
        self.game = game
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 36)
        
        # Create buttons
        button_width = 200
        button_height = 50
        center_x = WIDTH // 2
        
        self.restart_button = Button(
            center_x - button_width - 20, 400,
            button_width, button_height,
            "RESTART", GREEN
        )
        
        self.menu_button = Button(
            center_x + 20, 400,
            button_width, button_height,
            "MENU", BLUE
        )
    
    def update(self, mouse_pos, hand_pos):
        """Update game over screen"""
        # Update buttons with both mouse and hand
        restart_clicked = self.restart_button.update(mouse_pos, hand_pos)
        menu_clicked = self.menu_button.update(mouse_pos, hand_pos)
        
        # Handle button clicks
        if restart_clicked:
            self.game.state = GameState.PLAYING
            self.game.reset()
        
        if menu_clicked:
            self.game.state = GameState.MENU
    
    def draw(self, screen):
        """Draw game over screen"""
        # Semi-transparent overlay
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        # Game Over text
        game_over_text = self.font_large.render("GAME OVER", True, RED)
        screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, 150))
        
        # Score
        score_text = self.font_medium.render(f"Score: {self.game.score}", True, WHITE)
        screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, 230))
        
        # High Score
        high_score_text = self.font_medium.render(f"High Score: {self.game.high_score}", True, YELLOW)
        screen.blit(high_score_text, (WIDTH//2 - high_score_text.get_width()//2, 280))
        
        # Stats
        stats = [
            f"Fruits Cut: {self.game.score // FRUIT_POINTS}",
            f"Missed Fruits: {self.game.misses}",
            f"Max Combo: {self.game.combo if hasattr(self.game, 'max_combo') else 0}"
        ]
        
        for i, stat in enumerate(stats):
            stat_text = self.font_small.render(stat, True, WHITE)
            screen.blit(stat_text, (WIDTH//2 - stat_text.get_width()//2, 330 + i * 40))
        
        # Draw buttons
        self.restart_button.draw(screen)
        self.menu_button.draw(screen)
        
        # Instructions
        instruct_text = self.font_small.render("Mouse click or hover for 1 second", True, (200, 200, 200))
        screen.blit(instruct_text, (WIDTH//2 - instruct_text.get_width()//2, 480))