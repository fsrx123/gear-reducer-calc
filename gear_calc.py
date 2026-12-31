"""Single-stage cylindrical gear reducer calculator.

Helps mechanical engineering students check gear geometry, output
speed and output torque for a single-stage cylindrical gear reducer
course project. Standard external spur gears, 20-degree pressure
angle assumed for the geometry figures.
"""
import argparse


def gear_pair(module, z1, z2):
    """Return basic geometry for a standard external gear pair."""
    if module <= 0:
        raise ValueError("module must be positive")
    if z1 <= 0 or z2 <= 0:
        raise ValueError("tooth counts must be positive")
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
    if z1 <= 0 or z2 <= 0:
        raise ValueError("tooth counts must be positive")
    return round(input_rpm * z1 / z2, 1)


def output_torque_nm(input_power_kw, output_rpm, efficiency=0.97):
    """Torque at the output shaft from input power and efficiency."""
    if output_rpm <= 0:
        raise ValueError("output speed must be positive")
    if not 0 < efficiency <= 1:
        raise ValueError("efficiency must be between 0 and 1")
    return round(9550 * input_power_kw * efficiency / output_rpm, 1)


def main():
    parser = argparse.ArgumentParser(
        description="Single-stage cylindrical gear reducer calculator"
    )
    parser.add_argument("--module", type=float, default=2.5, help="gear module (mm)")
    parser.add_argument("--z1", type=int, default=23, help="pinion teeth")
    parser.add_argument("--z2", type=int, default=81, help="gear teeth")
    parser.add_argument("--rpm", type=float, default=1440, help="input speed (rpm)")
    parser.add_argument("--power-kw", type=float, default=None,
                        help="input power (kW); enables torque output")
    parser.add_argument("--efficiency", type=float, default=0.97,
                        help="gear-pair efficiency, default 0.97")
    args = parser.parse_args()

    result = gear_pair(args.module, args.z1, args.z2)
    for key, value in result.items():
        print(f"{key}: {value}")
    rpm_out = output_speed(args.rpm, args.z1, args.z2)
    print(f"output_rpm: {rpm_out}")
    if args.power_kw is not None:
        torque = output_torque_nm(args.power_kw, rpm_out, args.efficiency)
        print(f"output_torque_nm: {torque}")


if __name__ == "__main__":
    main()
