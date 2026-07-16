import pygame
import random
import math
from core.settings import *

class SliceTrail:
    def __init__(self, start_pos, end_pos):
        self.start_pos = start_pos
        self.end_pos = end_pos
        self.points = self.generate_trail_points()
        self.lifetime = 25
        self.max_lifetime = 25
        self.width = 5
        self.color = (255, 255, 255)
        
        # Spark particles
        self.sparks = []
        self.create_sparks()
        
        # Glow effect
        self.glow_particles = []
        self.create_glow_particles()
        
        # Juice splatter (for fruit cuts)
        self.juice_particles = []
        
        # Sound flag (to be triggered by game)
        self.play_sound = True
    
    def generate_trail_points(self):
        """Generate points along the slice trail"""
        points = []
        num_points = 5
        
        # Add some randomness to make it look more natural
        for i in range(num_points):
            t = i / (num_points - 1)
            # Add slight curve
            mid_x = (self.start_pos[0] + self.end_pos[0]) / 2
            mid_y = (self.start_pos[1] + self.end_pos[1]) / 2
            
            # Bezier curve with control point offset
            offset = 10
            control_x = mid_x + offset * (random.random() - 0.5) * 2
            control_y = mid_y + offset * (random.random() - 0.5) * 2
            
            # Quadratic bezier
            x = (1-t)**2 * self.start_pos[0] + 2*(1-t)*t * control_x + t**2 * self.end_pos[0]
            y = (1-t)**2 * self.start_pos[1] + 2*(1-t)*t * control_y + t**2 * self.end_pos[1]
            
            points.append((x, y))
        
        return points
    
    def create_sparks(self):
        """Create spark particles along the slice"""
        num_sparks = 8
        slice_length = math.sqrt((self.end_pos[0] - self.start_pos[0])**2 + 
                               (self.end_pos[1] - self.start_pos[1])**2)
        
        for i in range(num_sparks):
            # Position along slice
            t = random.random()
            x = self.start_pos[0] * (1 - t) + self.end_pos[0] * t
            y = self.start_pos[1] * (1 - t) + self.end_pos[1] * t
            
            # Add some offset perpendicular to slice direction
            dx = self.end_pos[0] - self.start_pos[0]
            dy = self.end_pos[1] - self.start_pos[1]
            length = max(0.1, math.sqrt(dx*dx + dy*dy))
            perp_x = -dy / length
            perp_y = dx / length
            
            offset = random.uniform(-10, 10)
            x += perp_x * offset
            y += perp_y * offset
            
            # Velocity direction (perpendicular to slice + random)
            angle = math.atan2(dy, dx) + math.pi/2
            angle += random.uniform(-0.5, 0.5)
            speed = random.uniform(1, 3)
            
            self.sparks.append({
                'x': x,
                'y': y,
                'vx': math.cos(angle) * speed,
                'vy': math.sin(angle) * speed,
                'life': random.randint(15, 25),
                'size': random.uniform(1.5, 3.5),
                'color': random.choice([(255, 255, 200), (255, 200, 150), (200, 220, 255)])
            })
    
    def create_glow_particles(self):
        """Create glowing particles along the slice"""
        for i in range(6):
            t = random.random()
            x = self.start_pos[0] * (1 - t) + self.end_pos[0] * t
            y = self.start_pos[1] * (1 - t) + self.end_pos[1] * t
            
            self.glow_particles.append({
                'x': x,
                'y': y,
                'size': random.uniform(8, 15),
                'life': random.randint(10, 20),
                'max_life': 20,
                'color': (255, 255, 255, 150)
            })
    
    def create_juice_splatter(self, fruit_color):
        """Create juice particles when fruit is cut"""
        # Create splatter in slice direction
        dx = self.end_pos[0] - self.start_pos[0]
        dy = self.end_pos[1] - self.start_pos[1]
        angle = math.atan2(dy, dx)
        
        for i in range(12):
            # Random position along slice
            t = random.random()
            x = self.start_pos[0] * (1 - t) + self.end_pos[0] * t
            y = self.start_pos[1] * (1 - t) + self.end_pos[1] * t
            
            # Velocity away from slice line
            particle_angle = angle + random.uniform(-math.pi/2, math.pi/2)
            speed = random.uniform(3, 8)
            
            # Juice color variations
            r = min(255, max(0, fruit_color[0] + random.randint(-30, 30)))
            g = min(255, max(0, fruit_color[1] + random.randint(-30, 30)))
            b = min(255, max(0, fruit_color[2] + random.randint(-30, 30)))
            
            self.juice_particles.append({
                'x': x,
                'y': y,
                'vx': math.cos(particle_angle) * speed,
                'vy': math.sin(particle_angle) * speed,
                'life': random.randint(20, 40),
                'size': random.uniform(3, 7),
                'color': (r, g, b, 200),
                'gravity': 0.2
            })
    
    def update(self):
        """Update slice trail"""
        self.lifetime -= 1
        
        # Update sparks
        for spark in self.sparks[:]:
            spark['x'] += spark['vx']
            spark['y'] += spark['vy']
            spark['vx'] *= 0.92  # Friction
            spark['vy'] *= 0.92
            spark['life'] -= 1
            
            # Gravity effect
            spark['vy'] += 0.1
            
            if spark['life'] <= 0:
                self.sparks.remove(spark)
        
        # Update glow particles
        for particle in self.glow_particles[:]:
            particle['life'] -= 1
            particle['size'] *= 0.95  # Shrink over time
            
            if particle['life'] <= 0:
                self.glow_particles.remove(particle)
        
        # Update juice particles
        for particle in self.juice_particles[:]:
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['vy'] += particle['gravity']
            particle['life'] -= 1
            
            # Fade out
            particle['vx'] *= 0.96
            particle['vy'] *= 0.96
            
            if particle['life'] <= 0:
                self.juice_particles.remove(particle)
    
    def is_active(self):
        """Check if slice trail is still visible"""
        return self.lifetime > 0 or len(self.sparks) > 0 or len(self.juice_particles) > 0
    
    def draw(self, screen):
        """Draw slice trail to screen"""
        # Draw main trail with glow effect
        if len(self.points) > 1:
            # Calculate fade based on lifetime
            alpha = int(255 * (self.lifetime / self.max_lifetime))
            
            # Draw glow behind main line
            glow_width = max(1, int(self.width * 2 * (self.lifetime / self.max_lifetime)))
            glow_color = (255, 255, 200, alpha // 2)
            
            for i in range(len(self.points) - 1):
                # Glow line
                pygame.draw.line(screen, glow_color,
                               (int(self.points[i][0]), int(self.points[i][1])),
                               (int(self.points[i+1][0]), int(self.points[i+1][1])),
                               glow_width)
                
                # Main line
                line_width = max(1, int(self.width * (self.lifetime / self.max_lifetime)))
                color_with_alpha = self.color + (alpha,)
                pygame.draw.line(screen, color_with_alpha,
                               (int(self.points[i][0]), int(self.points[i][1])),
                               (int(self.points[i+1][0]), int(self.points[i+1][1])),
                               line_width)
        
        # Draw glow particles
        for particle in self.glow_particles:
            particle_alpha = int(150 * (particle['life'] / particle['max_life']))
            glow_surf = pygame.Surface((int(particle['size']*2), int(particle['size']*2)), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (255, 255, 200, particle_alpha),
                             (int(particle['size']), int(particle['size'])),
                             int(particle['size']))
            screen.blit(glow_surf, (int(particle['x'] - particle['size']),
                                  int(particle['y'] - particle['size'])))
        
        # Draw sparks
        for spark in self.sparks:
            spark_alpha = int(255 * (spark['life'] / 25))
            spark_size = int(spark['size'] * (spark['life'] / 25))
            
            if spark_size > 0:
                spark_color = spark['color'] + (spark_alpha,)
                spark_surf = pygame.Surface((spark_size*2, spark_size*2), pygame.SRCALPHA)
                pygame.draw.circle(spark_surf, spark_color,
                                 (spark_size, spark_size), spark_size)
                screen.blit(spark_surf, (int(spark['x'] - spark_size),
                                       int(spark['y'] - spark_size)))
        
        # Draw juice particles
        for particle in self.juice_particles:
            particle_alpha = int(200 * (particle['life'] / 40))
            particle_size = int(particle['size'] * (particle['life'] / 40))
            
            if particle_size > 0:
                juice_color = particle['color'][:3] + (particle_alpha,)
                juice_surf = pygame.Surface((particle_size*2, particle_size*2), pygame.SRCALPHA)
                
                # Draw juice drop (slightly elliptical)
                pygame.draw.ellipse(juice_surf, juice_color,
                                  (0, 0, particle_size*2, particle_size*1.5))
                
                # Draw highlight
                highlight_color = (min(255, particle['color'][0]+50),
                                 min(255, particle['color'][1]+50),
                                 min(255, particle['color'][2]+50),
                                 particle_alpha)
                pygame.draw.ellipse(juice_surf, highlight_color,
                                  (particle_size//2, particle_size//3,
                                   particle_size, particle_size//2))
                
                screen.blit(juice_surf, (int(particle['x'] - particle_size),
                                       int(particle['y'] - particle_size)))
    
    def get_slice_vector(self):
        """Get the direction vector of the slice"""
        dx = self.end_pos[0] - self.start_pos[0]
        dy = self.end_pos[1] - self.start_pos[1]
        length = max(0.1, math.sqrt(dx*dx + dy*dy))
        return dx/length, dy/length, length
    
    def get_midpoint(self):
        """Get the midpoint of the slice"""
        return ((self.start_pos[0] + self.end_pos[0]) / 2,
                (self.start_pos[1] + self.end_pos[1]) / 2)