import json
import math
from pathlib import Path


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


def pac3_mse_cost_comparison(
    kit_cost_min: int = 250000,
    kit_cost_max: int = 380000,
    pac3_cost_min: int = 4000000,
    pac3_cost_max: int = 5200000,
) -> dict:
    conservative_ratio = pac3_cost_min / kit_cost_max
    optimistic_ratio = pac3_cost_max / kit_cost_min
    mid_kit = (kit_cost_min + kit_cost_max) / 2
    mid_pac3 = (pac3_cost_min + pac3_cost_max) / 2
    mid_ratio = mid_pac3 / mid_kit
    return {
        "conservative_pac3_to_kit_ratio": round(conservative_ratio, 2),
        "optimistic_pac3_to_kit_ratio": round(optimistic_ratio, 2),
        "mid_pac3_to_kit_ratio": round(mid_ratio, 2),
        "conservative_savings_min_usd": pac3_cost_min - kit_cost_max,
        "optimistic_savings_max_usd": pac3_cost_max - kit_cost_min,
    }


def combined_echelon_pk(single_layer_pk: float, echelons: int = 2) -> float:
    if not 0.0 < single_layer_pk <= 1.0:
        raise ValueError("single_layer_pk must be in (0.0, 1.0]")
    return 1.0 - ((1.0 - single_layer_pk) ** echelons)


def expected_intercept_cost_usd(
    pk_min: float = 0.85,
    pk_max: float = 0.92,
    kit_cost_min: int = 250000,
    kit_cost_max: int = 380000,
    pac3_cost_min: int = 4000000,
    pac3_cost_max: int = 5200000,
    pac3_pk: float = 0.90,
) -> dict:
    if not (0.0 < pk_min <= pk_max <= 1.0) or not (0.0 < pac3_pk <= 1.0):
        raise ValueError("Probabilities must be within (0.0, 1.0] and pk_min <= pk_max")
    exp_kit_min = kit_cost_min / pk_max
    exp_kit_max = kit_cost_max / pk_min
    exp_pac3_min = pac3_cost_min / pac3_pk
    exp_pac3_max = pac3_cost_max / pac3_pk
    return {
        "pk_range": (pk_min, pk_max),
        "expected_kit_cost_range_usd": (round(exp_kit_min, 2), round(exp_kit_max, 2)),
        "expected_pac3_cost_range_usd": (round(exp_pac3_min, 2), round(exp_pac3_max, 2)),
        "conservative_expected_ratio": round(exp_pac3_min / exp_kit_max, 2),
        "optimistic_expected_ratio": round(exp_pac3_max / exp_kit_min, 2),
    }


def load_scenarios(config_path: str = "configs/abm_scenarios.json") -> dict:
    p = Path(config_path)
    with p.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def evaluate_scenarios(config_path: str = "configs/abm_scenarios.json") -> list:
    data = load_scenarios(config_path)
    base = data.get("baseline_reference", {})
    radius_m = float(base.get("corridor_radius_m", 20.0))
    results = []
    for sc in data.get("scenarios", []):
        v_target = float(sc.get("target_speed_mps", 1800.0))
        v_elem = float(sc.get("element_speed_mps", 2200.0))
        spacing_m = float(sc.get("layer_spacing_m", 90.0))
        mass_g = float(sc.get("element_mass_g", 20.0))
        v_rel = closing_speed_mps(v_target, v_elem)
        delay_ms = inter_echelon_delay_ms(spacing_m, v_target)
        energy_kj = kinetic_energy_kj(mass_g, v_rel)
        results.append({
            "id": sc.get("id", "unknown"),
            "temp_c": sc.get("ambient_temp_c"),
            "dive_deg": sc.get("dive_angle_deg"),
            "spacing_m": spacing_m,
            "salvo_drones": sc.get("salvo_drones"),
            "delay_ms": round(delay_ms, 2),
            "closing_mps": round(v_rel, 1),
            "energy_kj": round(energy_kj, 1),
            "corridor_m2": round(corridor_area_m2(radius_m), 1),
        })
    return results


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
    cmp_pac3 = pac3_mse_cost_comparison()
    print(
        "PAC-3 MSE ($4.0M-$5.2M) vs 1 kit ($250k-$380k) ratio: "
        f"{cmp_pac3['conservative_pac3_to_kit_ratio']}x (conservative) .. "
        f"{cmp_pac3['optimistic_pac3_to_kit_ratio']}x (optimistic), "
        f"mid {cmp_pac3['mid_pac3_to_kit_ratio']}x"
    )
    pk_eval = expected_intercept_cost_usd(pk_min=0.85, pk_max=0.92, pac3_pk=0.90)
    print(
        f"Expected cost per kill (P_k={pk_eval['pk_range'][0]:.2f}..{pk_eval['pk_range'][1]:.2f}): "
        f"${pk_eval['expected_kit_cost_range_usd'][0]:,.0f} - ${pk_eval['expected_kit_cost_range_usd'][1]:,.0f} "
        f"(vs PAC-3 MSE @ P_k=0.90: ${pk_eval['expected_pac3_cost_range_usd'][0]:,.0f} - "
        f"${pk_eval['expected_pac3_cost_range_usd'][1]:,.0f}, ratio {pk_eval['conservative_expected_ratio']}x..{pk_eval['optimistic_expected_ratio']}x)"
    )
    print("\n--- Scenarios from configs/abm_scenarios.json ---")
    for row in evaluate_scenarios():
        print(
            f"[{row['id']}] temp={row['temp_c']} C, dive={row['dive_deg']} deg, "
            f"spacing={row['spacing_m']} m -> delay={row['delay_ms']} ms, "
            f"v_rel={row['closing_mps']} m/s, E={row['energy_kj']} kJ, salvo={row['salvo_drones']}"
        )