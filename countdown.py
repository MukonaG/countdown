#Countdown calculator

import time
my_time= int(input("Enter time is seconds:"))

for i in range(my_time, 0, -1):
    seconds=i%60
    minutes=int(i/60)
    hours=int(i/3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}") #adds 0 padding
    time.sleep(1)
print("Time's up")
