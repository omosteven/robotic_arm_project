from pca9685 import PCA9685
# from picocat import Servos
from machine import I2C, Pin
from servo import Servos
from time import sleep

sda = Pin(6)
scl = Pin(7)
id = 1
i2c = I2C(id=id, sda=sda, scl=scl)

pca = PCA9685(i2c=i2c)
# pca.i2c = i2c
servo = Servos(i2c=i2c)
while True:
    # servo.position(index=0, degrees=0)
    servo.set_angle(index=0, degrees=0)
    servo.set_angle(index=1, degrees=0)
    servo.set_angle(index=2, degrees=0)
    servo.set_angle(index=3, degrees=0)
    servo.set_angle(index=4, degrees=0)
    # servo.position(index=1, degrees=0)
    # servo.position(index=2, degrees=0)
    sleep(1)
    # servo.position(index=0, degrees=240)
    servo.set_angle(index=0, degrees=180)
    servo.set_angle(index=1, degrees=180)
    servo.set_angle(index=2, degrees=180)
    servo.set_angle(index=3, degrees=180)
    servo.set_angle(index=4, degrees=180)

    # servo.position(index=1, degrees=240)
    # servo.position(index=2, degrees=240)
    sleep(1)
