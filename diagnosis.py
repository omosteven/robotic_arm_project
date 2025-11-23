from machine import Pin, I2C
import time

# CHANGE IF YOU USE DIFFERENT PINS
i2c = I2C(1, scl=Pin(7), sda=Pin(6), freq=400000)
ADDRESS = 0x40  # 64 decimal

MODE1 = 0x00
MODE2 = 0x01
LED0_ON_L = 0x06

print("\n---- PCA9685 DIAGNOSTIC ----")

# 1) I2C scan
print("Scanning I2C...")
scan = i2c.scan()
print("Found devices:", scan)

if ADDRESS not in scan:
    print("❌ ERROR: PCA9685 NOT FOUND on I2C")
    raise SystemExit

print("✔ PCA9685 detected!")

# 2) Read MODE1 register
try:
    mode1 = i2c.readfrom_mem(ADDRESS, MODE1, 1)[0]
    print("MODE1 initial value:", hex(mode1))
except Exception as e:
    print("❌ ERROR reading MODE1:", e)
    raise SystemExit

# 3) Try resetting MODE1
print("Writing RESET to MODE1...")
try:
    i2c.writeto_mem(ADDRESS, MODE1, bytes([0x00]))
    time.sleep(0.01)
    mode1_after = i2c.readfrom_mem(ADDRESS, MODE1, 1)[0]
    print("MODE1 after write:", hex(mode1_after))
except Exception as e:
    print("❌ ERROR writing MODE1 (chip refused command):", e)
    raise SystemExit

# 4) Write PWM test to channel 0
print("Writing PWM test to channel 0...")

try:
    # LED0_ON_L register, writing sequence for ON=0, OFF=2047 (half duty)
    i2c.writeto_mem(ADDRESS, LED0_ON_L, bytes([
        0x00,       # ON_L
        0x00,       # ON_H
        0xFF,       # OFF_L
        0x07,       # OFF_H (2047 = 0x07FF)
    ]))
    print("✔ PWM registers written successfully")

except Exception as e:
    print("❌ ERROR writing PWM registers:", e)
    raise SystemExit

# 5) Read back PWM registers
print("Reading back PWM registers...")
try:
    data = i2c.readfrom_mem(ADDRESS, LED0_ON_L, 4)
    print("Returned:", list(data))
except Exception as e:
    print("❌ ERROR reading PWM registers:", e)
    raise SystemExit

print("\n---- TEST COMPLETE ----")
print("If PWM registers read correctly, PCA9685 output should be active.")
