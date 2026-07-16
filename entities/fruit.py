import pygame
import random
import math
from core.settings import *

class Fruit:
    def __init__(self, x, y, fruit_type, image, half1_img, half2_img):
        self.x = x
        self.y = y
        self.type = fruit_type
        self.image = image
        self.half1_img = half1_img
        self.half2_img = half2_img
        
        # Physics - Will be set by game.py with faster speeds
        self.vx = 0
        self.vy = 0
        self.radius = 30
        
        # State
        self.is_cut = False
        self.half1_pos = (x, y)
        self.half2_pos = (x, y)
        self.half_vx = random.uniform(-4, 4)  # Increased for better effect
        self.half_vy = random.uniform(-8, -4)  # Increased
        
        # Rotation
        self.rotation = 0
        self.rotation_speed = random.uniform(-5, 5)
        
        # Splash particles
        self.particles = []
        self.create_particles()
    
    def create_particles(self):
        """Create juice particles for when fruit is cut"""
        for _ in range(8):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(2, 5)
            self.particles.append({
                'x': self.x,
                'y': self.y,
                'vx': math.cos(angle) * speed,
                'vy': math.sin(angle) * speed,
                'life': 30,
                'color': random.choice([(255, 100, 100), (255, 150, 50), (255, 200, 50)])
            })
    
    def update(self, gravity):
        """Update fruit position and state"""
        if not self.is_cut:
            # Apply gravity
            self.vy += gravity
            self.x += self.vx
            self.y += self.vy
            
            # Update rotation
            self.rotation += self.rotation_speed
            
            # Bounce off walls - ONLY LEFT WALL (right side has camera)
            if self.x < self.radius:
                self.x = self.radius
                self.vx *= -0.7
            elif self.x > (WIDTH - 350) - self.radius:  # Don't bounce into camera area
                self.x = (WIDTH - 350) - self.radius
                self.vx *= -0.7
        else:
            # Update halves
            self.half_vy += gravity * 0.5
            
            self.half1_pos = (
                self.half1_pos[0] + self.half_vx,
                self.half1_pos[1] + self.half_vy
            )
            self.half2_pos = (
                self.half2_pos[0] - self.half_vx,
                self.half2_pos[1] + self.half_vy
            )
            
            # Update particles
            for particle in self.particles[:]:
                particle['vy'] += gravity * 0.3
                particle['x'] += particle['vx']
                particle['y'] += particle['vy']
                particle['life'] -= 1
                if particle['life'] <= 0:
                    self.particles.remove(particle)
    
    def cut(self):
        """Cut the fruit"""
        if not self.is_cut:
            self.is_cut = True
            self.half1_pos = (self.x - 15, self.y)
            self.half2_pos = (self.x + 15, self.y)
            return True
        return False
    
    def draw(self, screen):
        """Draw fruit to screen"""
        if not self.is_cut:
            # Draw whole fruit with rotation
            rotated = pygame.transform.rotate(self.image, self.rotation)
            rect = rotated.get_rect(center=(int(self.x), int(self.y)))
            screen.blit(rotated, rect)
            
            # Draw glow effect
            pygame.draw.circle(screen, (255, 255, 255, 30), 
                             (int(self.x), int(self.y)), 
                             self.radius + 5)
        else:
            # Draw halves
            if self.half1_img:
                half1_rotated = pygame.transform.rotate(self.half1_img, self.rotation)
                rect1 = half1_rotated.get_rect(center=(int(self.half1_pos[0]), int(self.half1_pos[1])))
                screen.blit(half1_rotated, rect1)
            
            if self.half2_img:
                half2_rotated = pygame.transform.rotate(self.half2_img, -self.rotation)
                rect2 = half2_rotated.get_rect(center=(int(self.half2_pos[0]), int(self.half2_pos[1])))
                screen.blit(half2_rotated, rect2)
            
            # Draw particles
            for particle in self.particles:
                alpha = int(255 * (particle['life'] / 30))
                size = int(5 * (particle['life'] / 30))
                color = particle['color'] + (alpha,)
                
                surf = pygame.Surface((size*2, size*2), pygame.SRCALPHA)
                pygame.draw.circle(surf, color, (size, size), size)
                screen.blit(surf, (int(particle['x']) - size, int(particle['y']) - size))