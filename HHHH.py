import math

def rotation(x, y, theta):
    theta = math.radians(theta)  # Convert degrees to radians
    
    x_new = x * math.cos(theta) - y * math.sin(theta)
    y_new = x * math.sin(theta) + y * math.cos(theta)
    return x_new, y_new 


print(rotation(20, 30, 15))  # Example usage

print(rotation(1, 30, -45))   # Example usage

def invers_rotation(x, y, theta):  
    theta = math.radians(theta)  # Convert degrees to radians
    
    x_new = x * math.cos(-theta) - y * math.sin(-theta)
    y_new = x * math.sin(-theta) + y * math.cos(-theta)
    return x_new, y_new

print(invers_rotation(10, 30, 35))  # Example usage 

print(invers_rotation(1, 10, 30))   # Example usage