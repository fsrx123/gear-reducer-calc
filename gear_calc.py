"""Single-stage cylindrical gear reducer calculator.

Helps mechanical engineering students check gear geometry for a
single-stage cylindrical gear reducer course project.
"""
import math

def gear_pair(module, z1, z2):
    """Return basic geometry for a standard external gear pair."""
    d1 = module * z1
    d2 = module * z2
    return {
        "ratio": round(z2 / z1, 3),
        "centre_distance_mm": module * (z1 + z2) / 2,
        "pinion_pitch_d_mm": d1,
        "gear_pitch_d_mm": d2,
        "pinion_tip_d_mm": d1 + 2 * module,
        "gear_tip_d_mm": d2 + 2 * module,
        "pinion_root_d_mm": d1 - 2.5 * module,
        "gear_root_d_mm": d2 - 2.5 * module,
    }

def output_speed(input_rpm, z1, z2):
    return round(input_rpm * z1 / z2, 1)

if __name__ == "__main__":
    print(gear_pair(module=2.5, z1=23, z2=81))
    print("output rpm:", output_speed(1440, 23, 81))
