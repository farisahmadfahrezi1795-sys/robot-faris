
from pid_controller import PIDController

# Membuat objek PID
pid = PIDController(
    kp=1.0,
    ki=0.1,
    kd=0.05,
    setpoint=100
)

# Simulasi pengukuran sistem
measurements = [0, 20, 40, 60, 75, 85, 92, 96, 99]

dt = 1.0

print("Simulasi Perhitungan PID")
print("------------------------")

for measurement in measurements:
    output = pid.compute(measurement, dt)

    print(
        f"Setpoint: {pid.setpoint}, "
        f"Measurement: {measurement}, "
        f"Output PID: {output:.2f}"
    )
