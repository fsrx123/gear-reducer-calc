import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from gear_calc import gear_pair, output_speed, output_torque_nm


def test_course_project_example():
    result = gear_pair(module=2.5, z1=23, z2=81)
    assert result["ratio"] == 3.522
    assert result["centre_distance_mm"] == 130.0
    assert result["pinion_pitch_d_mm"] == 57.5
    assert result["gear_pitch_d_mm"] == 202.5
    assert result["pinion_tip_d_mm"] == 62.5
    assert result["gear_tip_d_mm"] == 207.5


def test_output_speed_and_torque():
    assert output_speed(1440, 23, 81) == 408.9
    assert output_torque_nm(4.0, 408.9) == 90.6


def test_invalid_inputs():
    for bad in (lambda: gear_pair(0, 23, 81),
                lambda: gear_pair(2.5, 0, 81),
                lambda: output_torque_nm(4.0, 0)):
        try:
            bad()
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError")


if __name__ == "__main__":
    test_course_project_example()
    test_output_speed_and_torque()
    test_invalid_inputs()
    print("all tests passed")
