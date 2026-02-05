import math

def calculate_flight(v0=20, angle=45):
    g = 9.81
    radian_angle = math.radians(angle)
    distance = (v0**2 * math.sin(2 * radian_angle)) / g
    return distance

if __name__ == "__main__":
    res = calculate_flight()
    print(f"Distance: {res:.2f} m")
    print("Practice 2026: Success")