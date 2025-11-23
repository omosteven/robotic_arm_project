# adafruit_pca9685.py
# Minimal MicroPython PCA9685 driver for Raspberry Pi Pico
#
# Supports:
# - setting PWM frequency
# - controlling channels using duty_u16
#
# Written for MicroPython compatibility (no bus device dependency)

import time

_MODE1              = 0x00
_MODE2              = 0x01
_SUBADR1            = 0x02
_SUBADR2            = 0x03
_SUBADR3            = 0x04
_PRESCALE           = 0xFE
_LED0_ON_L          = 0x06
_LED0_ON_H          = 0x07
_LED0_OFF_L         = 0x08
_LED0_OFF_H         = 0x09
_ALL_LED_ON_L       = 0xFA
_ALL_LED_ON_H       = 0xFB
_ALL_LED_OFF_L      = 0xFC
_ALL_LED_OFF_H      = 0xFD
_RESTART            = 0x80
_SLEEP              = 0x10
_ALLCALL            = 0x01
_INVRT              = 0x10
_OUTDRV             = 0x04


class PCAChannels:
    def __init__(self, pca):
        self.pca = pca

    def __getitem__(self, index):
        return PCAChannel(self.pca, index)


class PCAChannel:
    def __init__(self, pca, index):
        self.pca = pca
        self.index = index

    @property
    def duty_u16(self):
        return self.pca._get_channel_duty(self.index)

    @duty_u16.setter
    def duty_u16(self, value):
        self.pca._set_channel_duty(self.index, value)


class PCA9685:
    def __init__(self, i2c, address=0x40):
        self.i2c = i2c
        self.address = address

        self.reset()

        self.channels = PCAChannels(self)

    def reset(self):
        self._write_byte(_MODE1, _RESTART)
        time.sleep_ms(10)

    @property
    def freq(self):
        return self._frequency

    @freq.setter
    def freq(self, freq_hz):
        self._frequency = freq_hz
        prescale_val = int(25000000.0 / (4096 * freq_hz) - 1)

        old_mode = self._read_byte(_MODE1)
        new_mode = (old_mode & 0x7F) | _SLEEP

        self._write_byte(_MODE1, new_mode)
        self._write_byte(_PRESCALE, prescale_val)
        self._write_byte(_MODE1, old_mode)
        time.sleep_ms(5)
        self._write_byte(_MODE1, old_mode | 0x80)

    def _set_channel_duty(self, channel, duty_u16):
        duty = int((duty_u16 / 65535) * 4095)
        if duty < 0:
            duty = 0
        if duty > 4095:
            duty = 4095

        reg = _LED0_ON_L + 4 * channel

        self.i2c.writeto_mem(self.address, reg, bytes([0x00, 0x00, duty & 0xFF, duty >> 8]))

    def _get_channel_duty(self, channel):
        reg = _LED0_ON_L + 4 * channel
        data = self.i2c.readfrom_mem(self.address, reg, 4)
        duty = data[2] | (data[3] << 8)
        duty_u16 = int((duty / 4095) * 65535)
        return duty_u16

    # Low-level I2C helpers
    def _write_byte(self, register, value):
        self.i2c.writeto_mem(self.address, register, bytes([value]))

    def _read_byte(self, register):
        return int.from_bytes(self.i2c.readfrom_mem(self.address, register, 1), "little")
