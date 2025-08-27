
print("1,-add ")
print("2,-sub ")
print("3,-multiply ")
print("4,-divide ")
option = int(input("enter your option: "))

if(option in[1,2,3,4]):
    num1 = int(input("enter first number: "))
    num2 = int(input("enter second number: "))
    
    if(option == 1):
        result = num1 + num2
    elif(option == 2):
        result = num1 - num2
    elif(option == 3):
        result = num1 * num2
    elif(option == 4):
        result = num1 / num2
        
    print(f"The result of the operation is {result}")
else:
    print("invalid option entered")
