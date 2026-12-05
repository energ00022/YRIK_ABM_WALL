import math


def corridor_area_m2(radius_m: float = 20.0) -> float:
    return math.pi * (radius_m ** 2)


def inter_echelon_delay_ms(spacing_m: float = 90.0, target_speed_mps: float = 1800.0) -> float:
    return (spacing_m / target_speed_mps) * 1000.0


def closing_speed_mps(target_speed_mps: float = 1800.0, element_speed_mps: float = 2200.0) -> float:
    return target_speed_mps + element_speed_mps


def kinetic_energy_kj(mass_g: float = 20.0, speed_mps: float = 4000.0) -> float:
    mass_kg = mass_g / 1000.0
    return 0.5 * mass_kg * (speed_mps ** 2) / 1000.0


if __name__ == "__main__":
    print(f"Corridor area (R=20 m): {corridor_area_m2():.1f} m^2")
    print(f"Layer delay (90 m @ 1800 m/s): {inter_echelon_delay_ms():.2f} ms")
    v_rel = closing_speed_mps()
    print(f"Closing speed: {v_rel:.0f} m/s")
    print(f"20 g element energy @ 4000 m/s: {kinetic_energy_kj(20.0, 4000.0):.1f} kJ")
