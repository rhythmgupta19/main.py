#1 half pyramid of star
for i in range(10):
    for j in range(i + 10 ):
        print("*",end = "")
    print()

#2 half pyramid of star(reverse)
for i in range (10):
    for j in range (10 - i):
        print("#",end = "")
    print()

#3 same in multiple of 10
for i in range(10):
    for j in range(i * 10):
        print("$",end = "")
    print()

#4
# for i in range(10):
#     for j in range(i * 10):
#         print("rhythm ",end = "rhythm is great")
#     print()


#5 fully pyramid star
for i in range (5):
    for s in range(5-i-1):
        print("",end = "")
    for j in range(i + 1):
        print("*",end = "")
        print()

#6 i verted half pyramid of star
for i in range (5):
    for  j in range(i, 5):
        print("$",end = "")
    print()

#7 pattern  of number
num = 1
for i in range (10):
    for j in range(i+1):
        print(num,end = "")
        num = num + 1
    print()

#8 print pattern 1,22,333,4444
num = 1
for i in range(6):
    for j in range(i+1):
        print(num,end= "")
    num = num + 1
    print()

#9 print pattern 12345,1234,123,12,1
for i in range (5):
    for j in range(5,i ,- 1):
        print(num,end = "")
        num = num + 1
    print()

#10 haollow retangle
rows = 5
cols = 10
for i in range (rows):
    if i  == 0 or i == rows -1:
         print("*" * cols)
    else:
        print("*"*(cols - 2) + "*")

#11 boy and girl holding hands
scene = '''
    O     O
   /|\\   /|\\
   / \\   / \\
   Boy   Girl
  Holding Hands <3
'''
print(scene)