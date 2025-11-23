# pca9685.py - minimal MicroPython driver for PCA9685

import time

_MODE1 = 0x00
_PRESCALE = 0xFE
_LED0_ON_L = 0x06

class PCA9685:
    def __init__(self, i2c, address=0x40):
        self.i2c = i2c
        self.address = address

        self.reset()
        self.freq(50)

    def reset(self):
        try:
            self.i2c.writeto_mem(self.address, _MODE1, b"\x00")
        except Exception as e:
            print("error", e)
        time.sleep_ms(10)

    def freq(self, hz):
        prescale = int(25000000 / (4096 * hz) - 1)
        self.i2c.writeto_mem(self.address, _MODE1, b"\x10")  
        self.i2c.writeto_mem(self.address, _PRESCALE, bytes([prescale]))
        self.i2c.writeto_mem(self.address, _MODE1, b"\x80")
        time.sleep_ms(5)

    def duty(self, channel, on, off):
        reg = _LED0_ON_L + 4 * channel
        self.i2c.writeto_mem(self.address, reg, bytes([
            on & 0xFF, on >> 8, off & 0xFF, off >> 8
        ]))

    def servo_pulse(self, channel, microseconds):
        ticks = int(microseconds * 4096 * self.hz / 1000000)
        self.duty(channel, 0, ticks)
