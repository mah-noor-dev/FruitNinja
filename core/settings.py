import pygame

# Screen
WIDTH = 1280
HEIGHT = 720
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 50, 50)
GREEN = (50, 255, 50)
BLUE = (50, 150, 255)
YELLOW = (255, 255, 50)
ORANGE = (255, 150, 50)
PURPLE = (180, 50, 255)
BACKGROUND_COLOR = (20, 25, 45)

# Game
GRAVITY = 0.5
FRUIT_SPAWN_RATE = 45  # Faster spawns
BOMB_SPAWN_RATE = 150  # More frequent bombs
MAX_FRUITS = 12  # Reduced for better performance
INITIAL_LIVES = 3
FRUIT_POINTS = 10
BOMB_PENALTY = -50
COMBO_MULTIPLIER = 1.5
MAX_COMBO = 10

# Fruit types - ONLY YOUR 5 FRUITS
FRUIT_TYPES = ["apple", "banana", "orange", "watermelon", "kiwi"]
FRUIT_COLORS = {
    "apple": RED,
    "banana": YELLOW,
    "orange": ORANGE,
    "watermelon": GREEN,
    "kiwi": (100, 180, 50)  # Fixed kiwi color (green)
}

# Fruit speeds - FASTER!
MIN_FRUIT_VX = -4  # Increased from -2
MAX_FRUIT_VX = 4   # Increased from 2
MIN_FRUIT_VY = -18 # Increased from -12 (more upward force)
MAX_FRUIT_VY = -12 # Increased from -8

# Bomb speeds
MIN_BOMB_VX = -2.5
MAX_BOMB_VX = 2.5
MIN_BOMB_VY = -14
MAX_BOMB_VY = -9

# Game area (avoid camera area in top-right)
CAMERA_WIDTH = 340  # Camera + margin
GAME_AREA_X = 0
GAME_AREA_Y = 0
GAME_AREA_WIDTH = WIDTH - CAMERA_WIDTH
GAME_AREA_HEIGHT = HEIGHT

# Hand tracking
SWIPE_THRESHOLD = 40  # Increased for better detection
SLICE_COOLDOWN = 3    # Reduced for more responsive slicing