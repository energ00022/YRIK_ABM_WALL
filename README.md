# YRIK_ABM_WALL

Terminal-phase ballistic missile interception barrier concept adapted from YRIK_SWARM_WALL for high-speed diving targets (~1800 m/s nominal, 65-85 deg dive, H = 1800-2500 m, R = 20 m corridor, 2 staggered layers with 80-100 m spacing, 90-100 drones per salvo, 300 drones in rotation, -30 C to +30 C, GNSS-denied).

## Project Structure

* README.md - overview, repository layout, scenario usage, and script execution.
* docs/architecture.md - architecture notes and comparison between YRIK_SWARM_WALL and YRIK_ABM_WALL.
* configs/abm_wall_baseline.json - baseline architectural and cost parameters.
* configs/abm_scenarios.json - scenarios across dive angles (65-85 deg), layer spacing (80-100 m), and ambient temperatures (-30 C to +30 C).
* scripts/abm_ballistics.py - calculations for corridor area, inter-echelon timing, closing speed, kinetic energy, salvo size, 300-drone complex cost, PAC-3 MSE cost comparison, and scenario evaluation.

## Scenarios

configs/abm_scenarios.json defines operating points combining cold/nominal/warm temperatures (-30 C, 0 C, +30 C), dive angles (85 deg, 75 deg, 65 deg), and layer spacing (80 m, 90 m, 100 m) under GNSS-denied navigation (UWB + IMU + barometer).

## Running scripts/abm_ballistics.py

```powershell
Set-Location -Path "C:\Projects\YRIK_ABM_WALL"
python .\scripts\abm_ballistics.py
```