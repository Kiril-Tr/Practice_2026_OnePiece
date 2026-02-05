import math

g = 9.81

v0 = float(input("Enter initial velocity (m/s): "))
alpha = float(input("Enter launch angle (degrees): "))

theta = math.radians(alpha)

total_time = (2 * v0 * math.sin(theta)) / g
max_height = (v0**2 * math.sin(theta)**2) / (2 * g)
flight_range = (v0**2 * math.sin(2 * theta)) / g

print(f"Max Height: {max_height:.2f} m")
print(f"Flight Range: {flight_range:.2f} m")

print("Height per second:")
t = 0
while t <= total_time:
    h = (v0 * math.sin(theta) * t) - (0.5 * g * t**2)
    print(f"Time: {t} s -> Height: {h:.2f} m")
    t += 1