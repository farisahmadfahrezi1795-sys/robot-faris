
import unittest
from pid_controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_proportional_output(self):
        pid = PIDController(kp=2.0, ki=0.0, kd=0.0, setpoint=100)

        output = pid.compute(measurement=90, dt=1.0)

        self.assertAlmostEqual(output, 20.0)

    def test_integral_output(self):
        pid = PIDController(kp=0.0, ki=1.0, kd=0.0, setpoint=100)

        output = pid.compute(measurement=90, dt=1.0)

        self.assertAlmostEqual(output, 10.0)

    def test_derivative_output(self):
        pid = PIDController(kp=0.0, ki=0.0, kd=1.0, setpoint=100)

        pid.compute(measurement=90, dt=1.0)
        output = pid.compute(measurement=95, dt=1.0)

        self.assertAlmostEqual(output, -5.0)

    def test_invalid_dt(self):
        pid = PIDController(kp=1.0, ki=0.1, kd=0.05)

        with self.assertRaises(ValueError):
            pid.compute(measurement=50, dt=0)

    def test_anti_windup(self):
        pid = PIDController(
            kp=2.0,
            ki=1.0,
            kd=0.0,
            setpoint=100,
            output_min=-100,
            output_max=100
        )

        output = pid.compute(measurement=0, dt=1.0)

        self.assertAlmostEqual(output, 100.0)
        self.assertAlmostEqual(pid.integral, 0.0)


if __name__ == "__main__":
    unittest.main()
