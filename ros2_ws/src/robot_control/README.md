
# PID Controller

Program ini merupakan implementasi sederhana kontrol PID menggunakan Python.

## Parameter PID

- Kp: Proportional gain
- Ki: Integral gain
- Kd: Derivative gain
- Setpoint: Nilai target sistem

## Menjalankan Simulasi

Jalankan perintah:

```bash
python ros2_ws/src/robot_control/main.py
```

## Menjalankan Unit Test

Jalankan perintah:

```bash
python -m unittest discover -s ros2_ws/src/robot_control -p "test_*.py" -v
```
