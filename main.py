import pygame
import sys
from core.game import Game
from input.hand_tracker import HandTracker
from utils.loader import AssetLoader

def main():
    pygame.init()
    
    # Setup game
    game = Game()
    hand_tracker = HandTracker()
    
    clock = pygame.time.Clock()
    
    try:
        while True:
            # Process events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    hand_tracker.release()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        hand_tracker.release()
                        sys.exit()
            
            # Get hand position
            hand_pos = hand_tracker.get_hand_position()
            swipe = hand_tracker.check_swipe()
            
            # Update game
            game.update(hand_pos, swipe)
            
            # Draw everything
            game.draw()
            hand_tracker.draw_hand_overlay(game.screen)
            
            pygame.display.flip()
            clock.tick(game.fps)
            
    except KeyboardInterrupt:
        pygame.quit()
        hand_tracker.release()
        sys.exit()

if __name__ == "__main__":
    main()