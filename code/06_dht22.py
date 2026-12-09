import time
import board
import adafruit_dht

sensor = adafruit_dht.DHT22(board.D4, use_pulseio=False)
try:
    for _ in range(10):
        try:
            print(sensor.temperature, "C", sensor.humidity, "%")
        except RuntimeError as err:
            print("Retry:", err)
        time.sleep(2.5)
finally:
    sensor.exit()
