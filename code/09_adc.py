from gpiozero import MCP3008
from time import sleep

pot = MCP3008(channel=0)
try:
    while True:
        value = pot.value
        print("Raw:", pot.raw_value, "Voltage:", round(value * 3.3, 2))
        sleep(0.5)
finally:
    pot.close()
