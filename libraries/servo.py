from machine import Pin, PWM

class Servo:
    def __init__(self, pin, min_us=500, max_us=2500, freq=50):
        self.pwm = PWM(Pin(pin))
        self.pwm.freq(freq)
        self.min_us = min_us
        self.max_us = max_us
        self.period = 1000000 // freq  # in microseconds

    def set_angle(self, degrees):
        us = self.min_us + (self.max_us - self.min_us) * degrees / 180
        duty = int(us * 65535 / self.period)
        self.pwm.duty_u16(duty)
