import math

def check_line_circle_collision(line_start, line_end, circle_center, circle_radius):
    """
    Check if a line segment intersects with a circle.
    Returns True if they intersect.
    """
    # Vector from line start to end
    line_vec = (line_end[0] - line_start[0], line_end[1] - line_start[1])
    line_len = math.sqrt(line_vec[0]**2 + line_vec[1]**2)
    
    if line_len == 0:
        # Line is a point
        distance = math.sqrt((circle_center[0] - line_start[0])**2 + 
                           (circle_center[1] - line_start[1])**2)
        return distance <= circle_radius
    
    # Normalize line vector
    line_dir = (line_vec[0] / line_len, line_vec[1] / line_len)
    
    # Vector from line start to circle center
    to_circle = (circle_center[0] - line_start[0], circle_center[1] - line_start[1])
    
    # Project circle center onto line
    projection = to_circle[0] * line_dir[0] + to_circle[1] * line_dir[1]
    
    # Find closest point on line segment to circle center
    if projection < 0:
        closest_point = line_start
    elif projection > line_len:
        closest_point = line_end
    else:
        closest_point = (line_start[0] + projection * line_dir[0],
                        line_start[1] + projection * line_dir[1])
    
    # Check distance from closest point to circle center
    dx = closest_point[0] - circle_center[0]
    dy = closest_point[1] - circle_center[1]
    distance = math.sqrt(dx**2 + dy**2)
    
    return distance <= circle_radius

def check_circle_collision(circle1, circle2):
    """Check if two circles intersect"""
    dx = circle1[0] - circle2[0]
    dy = circle1[1] - circle2[1]
    distance = math.sqrt(dx**2 + dy**2)
    return distance <= (circle1[2] + circle2[2])

def check_point_circle_collision(point, circle_center, circle_radius):
    """Check if a point is inside a circle"""
    dx = point[0] - circle_center[0]
    dy = point[1] - circle_center[1]
    distance = math.sqrt(dx**2 + dy**2)
    return distance <= circle_radius

def check_rect_circle_collision(rect, circle_center, circle_radius):
    """Check if a rectangle and circle intersect"""
    # Find closest point on rectangle to circle center
    closest_x = max(rect.left, min(circle_center[0], rect.right))
    closest_y = max(rect.top, min(circle_center[1], rect.bottom))
    
    # Calculate distance
    dx = circle_center[0] - closest_x
    dy = circle_center[1] - closest_y
    distance = math.sqrt(dx**2 + dy**2)
    
    return distance <= circle_radius