#  in this exercise, we will use the time module
#  to get the current time and print it in different formats.
# We will use the strftime function to format the time.

import time
timestamp =  time.strftime('%H:%M:%S')
print(timestamp)
timestamp = time.strftime('%H')
print(timestamp)
timestamp = time.strftime('%M')
print(timestamp)
timestamp = time.strftime('%S')
print(timestamp)