from machine import Pin, I2C
import time

from libraries.adafruit_pca9685 import PCA9685

i2c = I2C(1, scl=Pin(3), sda=Pin(2))

pca = PCA9685(i2c)
pca.freq = 50  # Required for servos

# move servo on channel 0
while True:
    pca.channels[0].duty_u16 = 2000
    print('right')
    time.sleep(1)
    pca.channels[0].duty_u16 = 9000
    print('left')
    time.sleep(1)


# from machine import Pin, I2C
# import time

# i2c = I2C(1, scl=Pin(3), sda=Pin(2))

# while True:
#     devices = i2c.scan()
#     if devices:
#         print("I2C devices found:", [hex(d) for d in devices])
#     else:
#         print("No I2C devices found...")
#     time.sleep(1)
