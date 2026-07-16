import cv2
import mediapipe as mp
import pygame
import numpy as np
from collections import deque
from core.settings import *

class HandTracker:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5
        )
        
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        self.screen_width = WIDTH
        self.screen_height = HEIGHT
        
        # Camera feed properties
        self.camera_feed = None
        self.camera_rect = pygame.Rect(WIDTH - 320 - 20, 20, 320, 240)  # Top-right corner
        
        # Hand tracking data
        self.hand_positions = deque(maxlen=5)
        self.current_pos = None
        self.swipe_detected = False
        self.swipe_cooldown = 0
        
        # For drawing landmarks on camera feed
        self.mp_draw = mp.solutions.drawing_utils
        
    def get_hand_position(self):
        """Get index finger position from webcam with NATURAL MOVEMENT"""
        ret, frame = self.cap.read()
        if not ret:
            return None
        
        # Store original frame for camera feed
        self.camera_feed = frame.copy()
        
        # Process with MediaPipe on RGB
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb)
        
        hand_pos = None
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Draw landmarks on camera feed
                self.mp_draw.draw_landmarks(
                    self.camera_feed, 
                    hand_landmarks, 
                    self.mp_hands.HAND_CONNECTIONS,
                    self.mp_draw.DrawingSpec(color=(0, 255, 0), thickness=2),
                    self.mp_draw.DrawingSpec(color=(0, 0, 255), thickness=2)
                )
                
                # Get index finger tip (landmark 8)
                h, w, _ = frame.shape
                index_x = hand_landmarks.landmark[8].x * w
                index_y = hand_landmarks.landmark[8].y * h
                
                # IMPORTANT: NO FLIPPING for natural movement
                # This means:
                # - When hand goes RIGHT on camera, cursor goes RIGHT on screen
                # - When hand goes LEFT on camera, cursor goes LEFT on screen
                # - When hand goes UP on camera, cursor goes UP on screen
                # - When hand goes DOWN on camera, cursor goes DOWN on screen
                
                # Scale to game screen - NATURAL MAPPING
                screen_x = int(index_x * self.screen_width / w)
                screen_y = int(index_y * self.screen_height / h)
                
                hand_pos = (screen_x, screen_y)
                
                # Check for swipe
                if len(self.hand_positions) > 0:
                    last_pos = self.hand_positions[-1]
                    dx = screen_x - last_pos[0]
                    dy = screen_y - last_pos[1]
                    speed = np.sqrt(dx*dx + dy*dy)
                    
                    if speed > SWIPE_THRESHOLD and self.swipe_cooldown <= 0:
                        self.swipe_detected = True
                        self.swipe_cooldown = SLICE_COOLDOWN
                
                # Add to history
                self.hand_positions.append(hand_pos)
                break  # Only track first hand
        
        self.current_pos = hand_pos
        
        # Update cooldown
        if self.swipe_cooldown > 0:
            self.swipe_cooldown -= 1
        
        return hand_pos
    
    def draw_camera_feed(self, screen):
        """Draw camera feed on screen WITH CORRECT ORIENTATION"""
        if self.camera_feed is not None:
            # Convert OpenCV frame to pygame surface
            camera_surf = self.cv2_to_pygame(self.camera_feed)
            
            # Scale to fit the rectangle
            camera_surf = pygame.transform.scale(camera_surf, 
                                                (self.camera_rect.width, 
                                                 self.camera_rect.height))
            
            # Draw background
            pygame.draw.rect(screen, (0, 0, 0), self.camera_rect)
            pygame.draw.rect(screen, (255, 255, 255), self.camera_rect, 2)
            
            # Draw camera feed
            screen.blit(camera_surf, self.camera_rect)
            
            # Draw label
            font = pygame.font.Font(None, 24)
            label = font.render("Camera Feed", True, (255, 255, 255))
            screen.blit(label, (self.camera_rect.x, self.camera_rect.y - 25))
    
    def cv2_to_pygame(self, frame):
        """Convert OpenCV frame to pygame surface WITHOUT FLIPPING"""
        # Convert BGR to RGB (no rotation or flipping)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Create pygame surface - keep original orientation
        return pygame.surfarray.make_surface(rgb.swapaxes(0, 1))
    
    def check_swipe(self):
        """Check if swipe was detected"""
        if self.swipe_detected:
            self.swipe_detected = False
            return True
        return False
    
    def draw_hand_overlay(self, surface):
        """Draw hand cursor on game screen"""
        if self.current_pos:
            pos = self.current_pos
            
            # Draw hand cursor (larger for visibility)
            pygame.draw.circle(surface, (0, 255, 0), pos, 25, 3)
            pygame.draw.circle(surface, (0, 255, 0), pos, 10)
            
            # Draw swipe indicator if swiping
            if self.swipe_cooldown > 0:
                pygame.draw.circle(surface, (255, 255, 0), pos, 35, 2)
                
                # Draw slice direction
                if len(self.hand_positions) > 1:
                    points = list(self.hand_positions)[-3:]
                    for i in range(len(points)-1):
                        alpha = 150
                        pygame.draw.line(surface, (255, 255, 0, alpha), 
                                       points[i], points[i+1], 4)
    
    def release(self):
        """Release resources"""
        self.cap.release()
        self.hands.close()