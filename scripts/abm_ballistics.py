import json
import math

def corridor_area(radius_m: float = 20.0) -> float:
return math.pi * (radius_m ** 2)

def layer_crossing_time_ms(spacing_m: float = 90.0, target_speed_mps: float = 1800.0) -> float:
return (spacing_m / target_speed_mps) * 1000.0

if __name__ == "__main__":
print(f"Corridor area (R=20m): {corridor_area():.1f} m^2")
print(f"Layer delta-t (90m @ 1800 m/s): {layer_crossing_time_ms():.2f} ms")
