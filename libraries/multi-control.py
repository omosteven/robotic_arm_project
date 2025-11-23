from machine import Pin, PWM
from time import sleep
from libraries.servo import Servo

servo1 = Servo(15)
servo2 = Servo(16)

while True:
    print("Revise")
    servo1.set_angle(0)
    servo2.set_angle(0)
    sleep(5)

    print("Interval")
    servo1.set_angle(90)
    servo2.set_angle(90)
    sleep(5)

    print("Full")
    servo1.set_angle(180)
    servo2.set_angle(180)
    sleep(5)
