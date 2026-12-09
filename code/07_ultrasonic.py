from gpiozero import DistanceSensor
from time import sleep

sensor = DistanceSensor(echo=24, trigger=23, max_distance=2)
try:
    while True:
        print(round(sensor.distance * 100, 1), "cm")
        sleep(0.5)
finally:
    sensor.close()
