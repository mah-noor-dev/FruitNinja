import pygame
import random
import math
from core.settings import *
from core.state import GameState, GameMode
from entities.fruit import Fruit
from entities.bomb import Bomb
from entities.slice import SliceTrail
from ui.hud import HUD
from ui.screens import StartScreen, GameOverScreen
from utils.loader import AssetLoader
from utils.physics import apply_gravity, calculate_trajectory
from utils.collision import check_line_circle_collision

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Fruit Ninja - Hand Tracking")
        
        # Game state
        self.state = GameState.MENU
        self.mode = GameMode.CLASSIC
        
        # Game objects
        self.fruits = []
        self.bombs = []
        self.slices = []
        self.explosions = []
        
        # Game stats
        self.score = 0
        self.lives = INITIAL_LIVES
        self.combo = 0
        self.misses = 0
        self.high_score = 0
        
        # Timers
        self.spawn_timer = 0
        self.game_time = 0
        self.combo_timer = 0
        self.combo_timeout = 90  # 1.5 seconds
        
        # Assets
        self.loader = AssetLoader()
        self.load_assets()
        
        # UI
        self.hud = HUD(self)
        self.start_screen = StartScreen(self)
        self.game_over_screen = GameOverScreen(self)
        
        # Physics
        self.gravity = GRAVITY
        
        # Screen properties
        self.width = WIDTH
        self.height = HEIGHT
        self.fps = FPS
        
        # Hand tracking
        self.last_hand_pos = None
        self.current_hand_pos = None
        
    def load_assets(self):
        """Load all game assets"""
        # Load images - ONLY YOUR 5 FRUITS
        self.fruit_images = {}
        for fruit_type in FRUIT_TYPES:
            try:
                # Try to load actual images
                main_img = self.loader.load_image(f"assets/images/fruits/{fruit_type}.png")
                half1 = self.loader.load_image(f"assets/images/fruits/{fruit_type}_half_1.png")
                half2 = self.loader.load_image(f"assets/images/fruits/{fruit_type}_half_2.png")
                self.fruit_images[fruit_type] = (main_img, half1, half2)
            except:
                # Create placeholder images specific to fruit type
                color = FRUIT_COLORS.get(fruit_type, WHITE)
                main_img = self.create_fruit_placeholder(color, fruit_type)
                half1, half2 = self.create_half_placeholders(color, fruit_type)
                self.fruit_images[fruit_type] = (main_img, half1, half2)
        
        # Load bomb images
        try:
            bomb_img = self.loader.load_image("assets/images/bomb/bomb.png")
            explosion_img = self.loader.load_image("assets/images/bomb/explosion.png")
        except:
            bomb_img = self.create_bomb_placeholder()
            explosion_img = self.create_explosion_placeholder()
        
        self.bomb_image = bomb_img
        self.explosion_image = explosion_img
        
        # Load sounds
        try:
            self.sounds = {
                "slice": self.loader.load_sound("assets/sounds/slice.wav"),
                "bomb": self.loader.load_sound("assets/sounds/bomb.wav"),
                "game_over": self.loader.load_sound("assets/sounds/game_over.wav"),
                "combo": self.loader.load_sound("assets/sounds/combo.wav")
            }
        except:
            # Create silent sounds if files don't exist
            self.sounds = {key: None for key in ["slice", "bomb", "game_over", "combo"]}
        
        # Load background
        try:
            self.background = self.loader.load_image("assets/images/ui/background.png")
            self.background = pygame.transform.scale(self.background, (WIDTH, HEIGHT))
        except:
            self.background = None
    
    def create_fruit_placeholder(self, color, fruit_type):
        """Create a placeholder fruit image specific to type"""
        surf = pygame.Surface((60, 60), pygame.SRCALPHA)
        
        if fruit_type == "apple":
            pygame.draw.circle(surf, color, (30, 30), 25)
            pygame.draw.rect(surf, (100, 70, 30), (28, 10, 4, 8))
            pygame.draw.polygon(surf, (50, 150, 50), 
                              [(30, 10), (40, 20), (30, 25)])
        
        elif fruit_type == "banana":
            # Banana shape
            pygame.draw.ellipse(surf, color, (15, 15, 30, 40))
            # Ends
            pygame.draw.circle(surf, (200, 150, 50), (20, 35), 5)
            pygame.draw.circle(surf, (200, 150, 50), (40, 35), 5)
        
        elif fruit_type == "orange":
            pygame.draw.circle(surf, color, (30, 30), 25)
            pygame.draw.rect(surf, (100, 70, 30), (29, 10, 2, 6))
            # Orange texture dots
            for i in range(8):
                angle = i * 45
                rad = math.radians(angle)
                x = 30 + math.cos(rad) * 15
                y = 30 + math.sin(rad) * 15
                pygame.draw.circle(surf, (255, 180, 50), (int(x), int(y)), 2)
        
        elif fruit_type == "watermelon":
            pygame.draw.circle(surf, color, (30, 30), 25)
            # Stripes
            for i in range(3):
                y = 20 + i * 10
                pygame.draw.line(surf, (30, 100, 30), (15, y), (45, y), 3)
            # Seeds
            seed_positions = [(25, 30), (35, 25), (30, 35)]
            for x, y in seed_positions:
                pygame.draw.ellipse(surf, (50, 50, 50), (x-3, y-2, 6, 4))
        
        elif fruit_type == "kiwi":
            # Kiwi green color
            kiwi_green = (100, 180, 50)
            pygame.draw.circle(surf, kiwi_green, (30, 30), 25)
            # Brown center
            pygame.draw.circle(surf, (180, 130, 70), (30, 30), 10)
            # Black seeds
            for i in range(20):
                angle = random.random() * 2 * math.pi
                dist = random.random() * 15
                x = 30 + math.cos(angle) * dist
                y = 30 + math.sin(angle) * dist
                pygame.draw.circle(surf, (30, 30, 30), (int(x), int(y)), 1)
        
        return surf
    
    def create_half_placeholders(self, color, fruit_type):
        """Create placeholder half images"""
        half1 = pygame.Surface((30, 60), pygame.SRCALPHA)
        half2 = pygame.Surface((30, 60), pygame.SRCALPHA)
        
        # Common half shape
        pygame.draw.ellipse(half1, color, (0, 5, 30, 50))
        pygame.draw.ellipse(half2, color, (0, 5, 30, 50))
        
        # Add fruit-specific details
        if fruit_type == "watermelon":
            # Watermelon flesh (red)
            pygame.draw.ellipse(half1, (255, 100, 100), (5, 15, 20, 30))
            pygame.draw.ellipse(half2, (255, 100, 100), (5, 15, 20, 30))
            # Seeds on half
            pygame.draw.ellipse(half1, (50, 50, 50), (10, 25, 6, 4))
        
        elif fruit_type == "kiwi":
            # Kiwi flesh (light green)
            kiwi_flesh = (150, 220, 100)
            pygame.draw.ellipse(half1, kiwi_flesh, (5, 15, 20, 30))
            pygame.draw.ellipse(half2, kiwi_flesh, (5, 15, 20, 30))
            # Kiwi center
            pygame.draw.circle(half1, (180, 130, 70), (15, 30), 8)
            pygame.draw.circle(half2, (180, 130, 70), (15, 30), 8)
            # Kiwi seeds
            for i in range(8):
                x = random.randint(5, 25)
                y = random.randint(20, 40)
                pygame.draw.circle(half1, (30, 30, 30), (x, y), 1)
                pygame.draw.circle(half2, (30, 30, 30), (x, y), 1)
        
        return half1, half2
    
    def create_bomb_placeholder(self):
        """Create placeholder bomb image"""
        surf = pygame.Surface((70, 70), pygame.SRCALPHA)
        # Body
        pygame.draw.circle(surf, (50, 50, 50), (35, 35), 30)
        # Metal bands
        pygame.draw.circle(surf, (80, 80, 80), (35, 35), 30, 3)
        pygame.draw.circle(surf, (80, 80, 80), (35, 35), 20, 2)
        # Fuse
        pygame.draw.rect(surf, (150, 100, 50), (33, 5, 4, 20))
        # Spark
        pygame.draw.circle(surf, (255, 200, 0), (35, 3), 5)
        return surf
    
    def create_explosion_placeholder(self):
        """Create placeholder explosion image"""
        surf = pygame.Surface((100, 100), pygame.SRCALPHA)
        for i in range(12):
            angle = i * 30
            rad = angle * 3.14159 / 180
            length = 40
            x1 = 50 + pygame.math.Vector2(1, 0).rotate(angle-5).x * 10
            y1 = 50 + pygame.math.Vector2(1, 0).rotate(angle-5).y * 10
            x2 = 50 + pygame.math.Vector2(1, 0).rotate(angle).x * length
            y2 = 50 + pygame.math.Vector2(1, 0).rotate(angle).y * length
            pygame.draw.line(surf, (255, 200, 0, 200), (x1, y1), (x2, y2), 6)
        
        pygame.draw.circle(surf, (255, 100, 0, 180), (50, 50), 30)
        return surf
    
    def reset(self):
        """Reset game to initial state"""
        self.state = GameState.PLAYING
        self.score = 0
        self.lives = INITIAL_LIVES
        self.combo = 0
        self.misses = 0
        self.game_time = 0
        
        self.fruits = []
        self.bombs = []
        self.slices = []
        self.explosions = []
        
        self.spawn_timer = 0
        self.combo_timer = 0
    
    def update(self, hand_pos, swipe_detected=False):
        """Update game logic"""
        self.current_hand_pos = hand_pos
        
        # Get mouse position for button clicks
        mouse_pos = pygame.mouse.get_pos()
        
        if self.state == GameState.MENU:
            # Update start screen with both mouse and hand
            self.start_screen.update(mouse_pos, hand_pos)
            
            # Also check for mouse clicks on buttons
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.start_screen.start_button.rect.collidepoint(event.pos):
                        self.state = GameState.PLAYING
                        self.reset()
                    elif self.start_screen.quit_button.rect.collidepoint(event.pos):
                        pygame.event.post(pygame.event.Event(pygame.QUIT))
            
        elif self.state == GameState.PLAYING:
            self.game_time += 1
            
            # Spawn objects
            self.spawn_timer += 1
            if self.spawn_timer >= FRUIT_SPAWN_RATE:
                self.spawn_fruit()
                self.spawn_timer = 0
            
            # Spawn bombs occasionally
            if self.game_time % BOMB_SPAWN_RATE == 0:
                self.spawn_bomb()
            
            # Update fruits
            for fruit in self.fruits[:]:
                fruit.update(self.gravity)
                if fruit.y > HEIGHT + 100:
                    self.fruits.remove(fruit)
                    if not fruit.is_cut:
                        self.misses += 1
                        self.combo = 0
                        self.combo_timer = 0
            
            # Update bombs
            for bomb in self.bombs[:]:
                bomb.update(self.gravity)
                if bomb.y > HEIGHT + 100:
                    self.bombs.remove(bomb)
            
            # Handle slicing
            if hand_pos and self.last_hand_pos and swipe_detected:
                self.handle_slice(self.last_hand_pos, hand_pos)
            
            # Update slices
            for slice_trail in self.slices[:]:
                slice_trail.update()
                if slice_trail.lifetime <= 0:
                    self.slices.remove(slice_trail)
            
            # Update combo timer
            if self.combo > 0:
                self.combo_timer += 1
                if self.combo_timer > self.combo_timeout:
                    self.combo = 0
                    self.combo_timer = 0
            
            # Check game over
            if self.misses >= INITIAL_LIVES:
                self.state = GameState.GAME_OVER
                if self.sounds["game_over"]:
                    self.sounds["game_over"].play()
                if self.score > self.high_score:
                    self.high_score = self.score
            
            self.last_hand_pos = hand_pos
            
        elif self.state == GameState.GAME_OVER:
            # Update game over screen with both mouse and hand
            self.game_over_screen.update(mouse_pos, hand_pos)
            
            # Also check for mouse clicks
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.game_over_screen.restart_button.rect.collidepoint(event.pos):
                        self.state = GameState.PLAYING
                        self.reset()
                    elif self.game_over_screen.menu_button.rect.collidepoint(event.pos):
                        self.state = GameState.MENU
    
    def spawn_fruit(self):
        """Spawn a new fruit - FIXED: Avoid camera area, FASTER speeds"""
        if len(self.fruits) >= MAX_FRUITS:
            return
            
        fruit_type = random.choice(FRUIT_TYPES)
        
        # Spawn in game area (LEFT SIDE ONLY, avoid camera area on right)
        # Camera is 340px wide (320px + 20px margin), so leave space
        max_x = WIDTH - 350  # Leave 350px on right for camera
        x = random.randint(50, max_x)
        y = HEIGHT + 50  # Start below screen
        
        # FASTER random velocity
        vx = random.uniform(MIN_FRUIT_VX, MAX_FRUIT_VX)
        vy = random.uniform(MIN_FRUIT_VY, MAX_FRUIT_VY)
        
        images = self.fruit_images.get(fruit_type)
        if images:
            fruit = Fruit(x, y, fruit_type, images[0], images[1], images[2])
            fruit.vx = vx
            fruit.vy = vy
            # Make fruits rotate faster for better effect
            fruit.rotation_speed = random.uniform(-8, 8)
            self.fruits.append(fruit)
    
    def spawn_bomb(self):
        """Spawn a bomb - FIXED: Avoid camera area, FASTER speeds"""
        # Spawn in game area (LEFT SIDE ONLY)
        max_x = WIDTH - 350  # Leave 350px on right for camera
        x = random.randint(50, max_x)
        y = HEIGHT + 50
        
        # FASTER bomb velocity
        vx = random.uniform(MIN_BOMB_VX, MAX_BOMB_VX)
        vy = random.uniform(MIN_BOMB_VY, MAX_BOMB_VY)
        
        bomb = Bomb(x, y, self.bomb_image, self.explosion_image)
        bomb.vx = vx
        bomb.vy = vy
        self.bombs.append(bomb)
    
    def handle_slice(self, start_pos, end_pos):
        """Handle slicing between two points"""
        # Create slice trail
        slice_trail = SliceTrail(start_pos, end_pos)
        self.slices.append(slice_trail)
        
        # Check fruit collisions
        fruits_cut = 0
        for fruit in self.fruits[:]:
            if not fruit.is_cut and check_line_circle_collision(start_pos, end_pos, (fruit.x, fruit.y), fruit.radius):
                fruit.cut()
                fruits_cut += 1
                # Add points with combo bonus
                points = FRUIT_POINTS * (1 + (self.combo * 0.5))
                self.score += int(points)
                
                # Add juice particles to slice trail based on fruit color
                fruit_color = FRUIT_COLORS.get(fruit.type, WHITE)
                slice_trail.create_juice_splatter(fruit_color)
        
        # Check bomb collisions
        for bomb in self.bombs[:]:
            if not bomb.is_exploding and check_line_circle_collision(start_pos, end_pos, (bomb.x, bomb.y), bomb.radius):
                bomb.explode()
                self.lives -= 1
                if self.sounds["bomb"]:
                    self.sounds["bomb"].play()
                if self.lives <= 0:
                    self.state = GameState.GAME_OVER
        
        # Update combo
        if fruits_cut > 0:
            self.combo += fruits_cut
            self.combo = min(self.combo, MAX_COMBO)
            self.combo_timer = 0
            
            # Play sound
            if self.sounds["slice"]:
                self.sounds["slice"].play()
            if fruits_cut >= 2 and self.sounds["combo"]:
                self.sounds["combo"].play()
    
    def draw(self):
        """Draw everything to screen"""
        # Draw background
        if self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill(BACKGROUND_COLOR)
        
        # Draw game objects - ONLY in game area
        for fruit in self.fruits:
            fruit.draw(self.screen)
        
        for bomb in self.bombs:
            bomb.draw(self.screen)
        
        for slice_trail in self.slices:
            slice_trail.draw(self.screen)
        
        # Draw UI based on state
        if self.state == GameState.MENU:
            self.start_screen.draw(self.screen)
        elif self.state == GameState.PLAYING:
            self.hud.draw(self.screen)
        elif self.state == GameState.GAME_OVER:
            self.game_over_screen.draw(self.screen)