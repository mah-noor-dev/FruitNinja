from enum import Enum

class GameState(Enum):
    MENU = "menu"
    PLAYING = "playing"
    GAME_OVER = "game_over"
    PAUSED = "paused"

class GameMode(Enum):
    CLASSIC = "classic"
    ARCADE = "arcade"
    ZEN = "zen"