import datetime
import time

print("Starting now...")
print(datetime.date.isoformat(datetime.date.today()))
print(time.strftime('%H:%M'))
print(time.strftime('%A %p'))
time.sleep(5)
