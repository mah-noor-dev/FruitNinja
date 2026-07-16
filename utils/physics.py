import pygame
import math

def apply_gravity(velocity_y, gravity, dt=1.0):
    """Apply gravity to vertical velocity"""
    return velocity_y + gravity * dt

def calculate_trajectory(x, y, vx, vy, gravity, time):
    """Calculate position after time with gravity"""
    new_x = x + vx * time
    new_y = y + vy * time + 0.5 * gravity * time * time
    return new_x, new_y

def bounce_off_walls(x, y, vx, vy, radius, screen_width, screen_height, damping=0.7):
    """Handle bouncing off screen edges"""
    new_vx, new_vy = vx, vy
    
    # Left wall
    if x < radius:
        x = radius
        new_vx = abs(vx) * damping
    
    # Right wall
    elif x > screen_width - radius:
        x = screen_width - radius
        new_vx = -abs(vx) * damping
    
    # Top wall (optional - can remove for fruit ninja style)
    if y < radius:
        y = radius
        new_vy = abs(vy) * damping
    
    return x, y, new_vx, new_vy

def calculate_distance(point1, point2):
    """Calculate distance between two points"""
    return math.sqrt((point2[0] - point1[0])**2 + (point2[1] - point1[1])**2)

def calculate_angle(point1, point2):
    """Calculate angle between two points in radians"""
    dx = point2[0] - point1[0]
    dy = point2[1] - point1[1]
    return math.atan2(dy, dx)