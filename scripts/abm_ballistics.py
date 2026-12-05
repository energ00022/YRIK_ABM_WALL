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


def salvo_drones_count(radius_m: float = 20.0, node_radius_m: float = 3.5, overlap: float = 1.25, echelons: int = 2) -> int:
    node_area = math.pi * (node_radius_m ** 2)
    per_layer = (corridor_area_m2(radius_m) / node_area) * overlap
    return math.ceil(per_layer * echelons)


def rotation_complex_cost_usd(
    drones_total: int = 300,
    unit_cost_min: int = 2200,
    unit_cost_max: int = 3400,
    kit_cost_min: int = 250000,
    kit_cost_max: int = 380000,
    complex_cost_min: int = 700000,
    complex_cost_max: int = 1050000,
) -> dict:
    drones_only_min = drones_total * unit_cost_min
    drones_only_max = drones_total * unit_cost_max
    return {
        "drones_only_range_usd": (drones_only_min, drones_only_max),
        "single_kit_100_range_usd": (kit_cost_min, kit_cost_max),
        "full_rotation_300_range_usd": (complex_cost_min, complex_cost_max),
    }


if __name__ == "__main__":
    print(f"Corridor area (R=20 m): {corridor_area_m2():.1f} m^2")
    print(f"Layer delay (90 m @ 1800 m/s): {inter_echelon_delay_ms():.2f} ms")
    v_rel = closing_speed_mps()
    print(f"Closing speed: {v_rel:.0f} m/s")
    print(f"20 g element energy @ 4000 m/s: {kinetic_energy_kj(20.0, 4000.0):.1f} kJ")
    print(f"Salvo drones (2 echelons, R=20 m): {salvo_drones_count()} (target range: 90-100)")
    costs = rotation_complex_cost_usd()
    print("300 drones series cost: ${0:,} - ${1:,}".format(*costs["drones_only_range_usd"]))
    print("Full 300-drone rotation complex: ${0:,} - ${1:,}".format(*costs["full_rotation_300_range_usd"]))