from machine import Pin, I2C
import time
from adafruit_pca9685 import PCA9685

i2c = I2C(1, scl=Pin(3), sda=Pin(2))
pca = PCA9685(i2c)
pca.freq = 50

ch = pca.channels[0]

while True:
    ch.duty_u16 = 0      # LOW
    time.sleep(1)
    ch.duty_u16 = 65000  # HIGH
    time.sleep(1)
