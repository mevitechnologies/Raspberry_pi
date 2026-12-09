from gpiozero import MotionSensor
from signal import pause

pir = MotionSensor(4)
pir.when_motion = lambda: print("Motion detected")
pir.when_no_motion = lambda: print("No motion")
pause()
