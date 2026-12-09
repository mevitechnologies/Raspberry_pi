from gpiozero import PWMLED
from time import sleep

led = PWMLED(18)
try:
    while True:
        for level in range(101):
            led.value = level / 100
            sleep(0.02)
        for level in range(100, -1, -1):
            led.value = level / 100
            sleep(0.02)
finally:
    led.close()
