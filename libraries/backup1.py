from machine import Pin
from time import sleep

# Setup LED
led = Pin(16, Pin.OUT)

# Setup pins
signal_out = Pin(13, Pin.OUT)
pin12 = Pin(12, Pin.IN, Pin.PULL_DOWN)
pin14 = Pin(14, Pin.IN, Pin.PULL_DOWN)

blink_enabled = True

def read_connections():
    # Briefly drive signal_out HIGH to test connections
    signal_out.value(1)
    sleep(0.002)  # 2 ms pulse
    connected_12 = pin12.value()
    connected_14 = pin14.value()
    signal_out.value(0)  # return LOW immediately
    return connected_12, connected_14

while True:
    pin12_state, pin14_state = read_connections()
    print("S2till running ---", pin12_state, pin14_state)

    if pin14_state and not pin12_state:
        blink_enabled = False
        print("→ STOP command detected")
    elif pin12_state and not pin14_state:
        blink_enabled = True
        print("→ RESUME command detected")
    elif pin12_state and pin14_state:
        print("⚠ Both connected — prioritizing STOP")
        blink_enabled = False

    # LED behavior
    if blink_enabled:
        led.on()
        sleep(0.4)
        led.off()
        sleep(0.4)
    else:
        led.off()
        sleep(0.1)
