import csv
import random
from datetime import datetime
from time import sleep

# Simulated data: replace with a real sensor reading later.
window = []
with open("readings.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "temperature_c", "moving_average", "status"])
    for _ in range(20):
        temp = round(random.uniform(25, 39), 2)
        window.append(temp)
        window = window[-5:]
        avg = sum(window) / len(window)
        status = "ALERT" if avg >= 32 else "NORMAL"
        writer.writerow([datetime.now().isoformat(), temp, round(avg, 2), status])
        f.flush()
        print(temp, round(avg, 2), status)
        sleep(1)
