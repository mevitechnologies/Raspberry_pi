import board
from adafruit_bme280 import basic as adafruit_bme280
from time import sleep

sensor = adafruit_bme280.Adafruit_BME280_I2C(board.I2C(), address=0x76)
while True:
    print(round(sensor.temperature, 2), "C")
    print(round(sensor.relative_humidity, 2), "% RH")
    print(round(sensor.pressure, 2), "hPa")
    sleep(2)
