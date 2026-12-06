
class PIDController:
    def __init__(
        self,
        kp,
        ki,
        kd,
        setpoint=0.0,
        output_min=-100.0,
        output_max=100.0
    ):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.setpoint = setpoint

        self.output_min = output_min
        self.output_max = output_max

        if output_min >= output_max:
            raise ValueError("output_min must be less than output_max")

        self.integral = 0.0
        self.previous_error = 0.0
        self.first_update = True

    def compute(self, measurement, dt):
        if dt <= 0:
            raise ValueError("dt must be greater than zero")

        error = self.setpoint - measurement

        if self.first_update:
            derivative = 0.0
            self.first_update = False
        else:
            derivative = (
                error - self.previous_error
            ) / dt

        # Menghitung kandidat nilai integral
        integral_candidate = self.integral + error * dt

        # Menghitung keluaran PID sebelum pembatasan
        output_unlimited = (
            self.kp * error
            + self.ki * integral_candidate
            + self.kd * derivative
        )

        # Conditional Integration (Anti-Windup)
        if output_unlimited > self.output_max:
            if self.ki * error <= 0:
                self.integral = integral_candidate

        elif output_unlimited < self.output_min:
            if self.ki * error >= 0:
                self.integral = integral_candidate

        else:
            self.integral = integral_candidate

        # Menghitung ulang keluaran PID
        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        # Membatasi keluaran PID
        output = max(
            self.output_min,
            min(self.output_max, output)
        )

        self.previous_error = error

        return output
