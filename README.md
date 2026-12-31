# Gear Reducer Calculator

A small open-source tool for mechanical engineering students to check
the basic geometry of a single-stage cylindrical gear reducer:
transmission ratio, centre distance, pitch/tip/root diameters,
output speed and output torque.

单级圆柱齿轮减速器计算小工具：传动比、中心距、分度圆/齿顶圆/齿根圆
直径、输出转速和输出转矩，适合机械类课程设计自查。

## Usage

Default example (module 2.5, pinion 23 teeth, gear 81 teeth,
input 1440 rpm):

```bash
python gear_calc.py
```

Your own parameters:

```bash
python gear_calc.py --module 2.5 --z1 23 --z2 81 --rpm 1440 --power-kw 4
```

Example output:

- ratio 3.522, centre distance 130 mm
- pinion pitch diameter 57.5 mm, gear pitch diameter 202.5 mm
- output speed about 408.9 rpm
- output torque about 90.6 N·m at 4 kW input (efficiency 0.97)

## Tests

```bash
python tests/test_gear_calc.py
```

## License

MIT
