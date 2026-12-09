from picamera2 import Picamera2
from time import sleep

camera = Picamera2()
camera.configure(camera.create_still_configuration())
camera.start()
sleep(2)
camera.capture_file("photo.jpg")
camera.stop()
camera.close()
print("Saved photo.jpg")
