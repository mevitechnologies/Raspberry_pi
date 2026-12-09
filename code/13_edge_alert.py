from gpiozero import LED
from time import sleep
import random

alarm = LED(17)
# Demo only: random readings stand in for sensor values.
try:
    while True:
        temp = round(random.uniform(25, 40), 1)
        if temp >= 32:
            alarm.on()
            print(temp, "C | ALERT")
        else:
            alarm.off()
            print(temp, "C | NORMAL")
        sleep(2)
finally:
    alarm.close()
