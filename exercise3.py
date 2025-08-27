# in this exercise we are writing a code to "wish Good after noon,Good morning,and Good night"
# import  time from datetime

import time
t = time.strftime('%H:%M:%S')
hour = int(time.strftime('%H'))
hour = int(input("enter the hour:"))
print(hour)

if(hour >= 0 and hour <12):
    print("good morning sir")
elif (hour >= 12 and hour <17):
    print("good afternoon sir")
elif (hour >=17 and hour < 24):
    print("good night sir")