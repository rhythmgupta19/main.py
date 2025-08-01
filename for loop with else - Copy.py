for i in range(7):
    print(i)


for i in range(8):
    print(i)
else:
    print("sorry,i not found")


for i in []:
    print(i)        #it directly execute else condition because there is no element in i.
else:
    print("Sorry,i not found")

#as we have learned before,the else clause is used along with the  if statement.
# python allow to use the "else" keyword to be used with "for" and "while" loop too. 
# the "else" block appear the body of the loop. 
# The statement in the else block will be executed after all the iteration are completed.
# the program exits the loop only after the else block executed. 

for i in range(8):
    print(i)
    if i == 5:
        break           # In this case else does not print because if else condition get executed it means
                        # loop does not break,it means loop is successfully completed. 
else:
    print("you have to work hard as you can")


for i in []:
    print(i)        # loop never run,because we are looping over an empty list so the body of the "for" loop never entered. 
    if i != 0:     
        break

else:
    print("executed successfully")


for i in range (9):
    print(i)
    if i == 12:         # In This "else" condition print because loop does not "break" because i in range 9
        break
else:
    print("executed successfully")


i = 0
while i<7:
    print(i)
    i = i+1         # It does not execute "else" condition because it break. 
    if i == 4:
       break
else:
    print("no i is found")
  

i = 0 
while i<34:
    print(i)
    i = i+2
    if i == 30:
       break
else:
    print(" else does not print")


    i = 0 
while i<50:
    print(i)
    i = i+2               # In this "else" condition executed.
    # if i == 30:
    #    break
else:
    print(" else does not print")


for x in range(18):
    print("iteration number {} in for loop".format(x+1))
else:
    print( "else block in loop")
print("out of loop")


for r in range(100):
    print("once the chapter encloses {} there is no chance for revival".format(r+2))
else:
    print(" Everything is going according to plan")
print("just focus on yourself,what others are thinking let them think")


i = 10
while i<= 14:
    print(i)
    i = i+1
    if i == 5:
        break
else:
    print("i am back")
print("this time i have to work hard")


i = 170
while i<=150:
    print(i)
    i= i+1              #In this case only else condition will execute because for loop does not satisfy
    if i == 179:
        break
else:
    print("get ready for dive into the world of errors")
print("iam ready to dive in the ocean of errors")


i= 10
while i <= 101:
    print(f" counting: {i}")
    i += 1
else:
    print("done counting without interruption")


#While loop with break else will not execute
i = 1
while i<=5:
    print(f"cheaking early:{i}")
    if i == 3:
        print("breaking early")
    i += 1
else:
    print("you will not see this")


# Searching for a number using while loop
numbers = [4,2,6,9,7,8]
i = 0
target = 9
while i < len(numbers):
    if numbers[i] == target:                           #FOUND
        print(f"Found {target} at index {i}")
        break
    i += 1
else:
    print(f"{target}not found in the list")


    # Searching for a number using while loop
numbers = [4,2,6,7,8]
i = 0
target = 9
while i < len(numbers):
    if numbers[i] == target:
        print(f"Found {target} at index {i}")                  # NOT FOUND
        break
    i += 1
else:
    print(f"{target}not found in the list")