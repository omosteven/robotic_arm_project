from machine import I2C, Pin
from time import sleep
import _thread
# import uasyncio as asyncio
# from threading import Thread
# from multiprocessing import Process

from servo import Servos
from ultrasonic import Ultrasonic


# for fingers
sda = Pin(6)
scl = Pin(7)

TRIG_PIN = 1
ECHO_PIN = 2

# for Ultrasonic sensor
trig = Pin(TRIG_PIN, Pin.OUT)
echo = Pin(ECHO_PIN, Pin.IN)

id = 1
i2c = I2C(id=id, sda=sda, scl=scl)

servo = Servos(i2c=i2c)
ultrasonic = Ultrasonic(trig=trig, echo=echo)

class Fingers:
    def __init__(self):
        self.thumb = 0
        self.index = 1
        self.middle = 2
        self.ring = 3
        self.little = 4

    def thumb(self, open=False):
        servo.set_angle(self.thumb, degrees=0 if open else 180)
    def index(self, open=False):
        servo.set_angle(self.index, degrees=0 if open else 180)
    def middle(self, open=False):
        servo.set_angle(self.middle, degrees=0 if open else 180)
    def ring(self, open=False):
        servo.set_angle(self.ring, degrees=0 if open else 180)
    def little(self, open=False):
            servo.set_angle(self.little, degrees=0 if open else 180)



# ultrasonic.track_distance_real()
def ultrasonic_loop():
    while True:
        dist = ultrasonic.get_distance_cm()
        if dist is None:
            print("No echo")
        if dist < 20:
            servo.set_angle(index=0, degrees=180)
            servo.set_angle(index=1, degrees=180)
            servo.set_angle(index=2, degrees=180)
            servo.set_angle(index=3, degrees=180)
            servo.set_angle(index=4, degrees=180)
            sleep(0.2)
        else: 
            servo.set_angle(index=0, degrees=0)
            servo.set_angle(index=1, degrees=0)
            servo.set_angle(index=2, degrees=0)
            servo.set_angle(index=3, degrees=0)
            servo.set_angle(index=4, degrees=0)
            print("Distance: {:.2f} cm".format(dist))
            sleep(0.2)

def servo_loop():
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

ultrasonic_loop()
# _thread.start_new_thread(ultrasonic_loop, ())
# servo_loop()
# sensors to use
# ultrasonic sensor to detect nearess
# async def main():
#     print("Starting async tasks....")
#     asyncio.create_task(servo_loop())
#     asyncio.create_task(ultrasonic_loop())
#     while True:
#         await asyncio.sleep(1)

# asyncio.run(main())