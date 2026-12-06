
class PIDController:
    def __init__(self, kp, ki, kd, setpoint=0.0):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.setpoint = setpoint

        self.integral = 0.0
        self.previous_error = 0.0
        self.first_update = True

    def compute(self, measurement, dt):
        if dt <= 0:
            raise ValueError("dt must be greater than zero")

        error = self.setpoint - measurement

        self.integral += error * dt

        if self.first_update:
            derivative = 0.0
            self.first_update = False
        else:
            derivative = (
                error - self.previous_error
            ) / dt

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        self.previous_error = error

        return output
