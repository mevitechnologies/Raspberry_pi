from gpiozero import OutputDevice
from time import sleep

buzzer = OutputDevice(17)
try:
    for _ in range(3):
        buzzer.on()
        sleep(0.3)
        buzzer.off()
        sleep(0.3)
finally:
    buzzer.close()
