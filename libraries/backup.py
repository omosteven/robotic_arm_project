from machine import Pin
from time import sleep

# Setup pins
led = Pin(16, Pin.OUT)
# led.on()

# GP13 provides HIGH signal
signal_out = Pin(13, Pin.OUT)
signal_out.value(1)

# Input pins
pin12 = Pin(12, Pin.IN, Pin.PULL_DOWN)
pin14 = Pin(14, Pin.IN, Pin.PULL_DOWN)

blink_enabled = True

def wait_for_disconnect():
    # Wait until both inputs are released (not connected)
    while pin12.value() == 1 or pin14.value() == 1:
        sleep(0.05)

while True:
    print("l---Loop---")
    # STOP blinking if GP13 ↔ GP14 connected
    if pin14.value() == 1:
        blink_enabled = False
        print("→ STOP command detected", pin14.value(), signal_out.value(),pin12.value(), blink_enabled)
        pin12.off()
        wait_for_disconnect()  # wait until disconnected
    # RESUME blinking if GP13 ↔ GP12 connected
    if pin12.value() == 1:
        blink_enabled = True
        print("→ RESUME command detected", pin14.value(), signal_out.value(),pin12.value())
        pin14.off()
        wait_for_disconnect()  # wait until disconnected
    # else:
        # print("All 14 & 12 are off", pin14.value(), signal_out.value(),pin12.value(), blink_enabled)

    # Perform LED blinking logic
    if blink_enabled:
        led.on()
        sleep(0.4)
        led.off()
        sleep(0.4)
    else:
        led.off()
        sleep(0.1)

# can we  go through the approach of a queue system? We have a queue storing tasks. For every gpio pin made high or low, it is added to the queue and the task goes. Once the task is done, the pin status will be reset (if low before, it becomes high and vice versa). The addition to the queue only happens immediately the pin status changes. There will be a dictionary or map of default pins and their default status and their instructions to keep track of to know when the status changes from trigger (not from reset). The basic instructions are the particular GPIO pin to turn on