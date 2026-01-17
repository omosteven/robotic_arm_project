from machine import time_pulse_us
import time

class Ultrasonic:
    def __init__(self, trig, echo):
        self.trig = trig
        self.echo = echo

    def get_distance_cm(self):
        self.trig.value(1)
        time.sleep_us(10)
        self.trig.value(0)

        # Wait for echo start (LOW → HIGH)
        start_time = time.ticks_us()
        timeout = 30000
        while self.echo.value() == 0:
            if time.ticks_diff(time.ticks_us(), start_time) > timeout:
                return None

        # Echo started → measure HIGH duration
        start = time.ticks_us()
        while self.echo.value() == 1:
            if time.ticks_diff(time.ticks_us(), start) > timeout:
                return None

        duration = time.ticks_diff(time.ticks_us(), start)
        return duration / 58.0  # cm
        # # Make sure TRIG is LOW
        # self.trig.value(0)
        # time.sleep_us(5)

        # # Send 10us pulse to TRIG
        # self.trig.value(1)
        # time.sleep_us(10)
        # self.trig.value(0)

        # # Measure the duration of HIGH pulse on ECHO
        # duration = time_pulse_us(self.echo, 1, 30000)  # 30ms timeout

        # if duration < 0:
        #     return None  # No echo received

        # # HC-SR04 formula: distance cm = duration / 58
        # distance_cm = duration / 58.0
        # return distance_cm
    
    def track_distance_real(self):
        while True:
            dist = self.get_distance_cm()
            if dist is None:
                print("No echo")
            else:
                print("Distance: {:.2f} cm".format(dist))
            time.sleep(0.2)

