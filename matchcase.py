x = int(input("enter the value"))
# x is the variable to match
match x:
    case 2:
        print("x is one")
    case 3:
        print ("x is three")
    case 5:
        print("x is five")
    case _:
        print("x is something else")

#   case is basially an else statement  
#  a match statement will compare a given
#  value of x to each case in order until it finds a match. 

# the match case consist of three main entities:
# 1. the match statement
# 2. the case statement
# 3. the underscore _ is a wildcard that matches anything or expression of each case
y  = int(input("enter the value"))

match y:
    case 1:
        print("y is one")
    case 2:
        print("y is two")
    case 3:
        print("y is three")
    case _ if y <18:
        print("y is less than 18")
    case _ if y > 18:
        print("y is greater than 18")
#  the underscore _ is a wildcard that matches anything or expression of each case
    case _:
        print("y is something else")

        # if no case is matched else case is matched

fruit = "mango"

match "mango":
    
 # case ("mango,banana,apple"):
 # it give output 'not a recognize' because 
 # python seesit as a tuple,not the individual values
    
    case "banana" | "apple" | "mango":
        print("fruit is mango")
    case "banana" | "apple":
        print("fruit is banana or apple")
    case _:
        print (" not a fruit recognize")

point = (1, 2)

match point:
    case (0,0):
        print ("point is origin")
    case (0,y):
        print ("point is on x-axis")
    case (x,0):
        print ("point is in y-axis")
    case (x,y):
        print ("point is in x-y axis")
    case _:
        print ("point is not recognize")

person = {"name": "Rhythm", "age": 20}

match person:
    case {"name": name, "age": age}:
        print(f"Name: {name}, Age: {age}")
    case _:
        print("Not a valid person dictionary.")
#  the match case consist of three main entities:


person2 = {"name": "shivansh", "gender": "male"}

match person2:
    case {"name": name,"gender": male}:
        print(f"Name: {name}, gender:{male}")
    case {"name": name,"gender": female}:
        print(f"Name: {name},gender:{female}")


data = {"status": 200, "data": {"user": "Rhythm", "id": 123}}

match data:
    case {"status": 200, "data": {"user": name, "id": user_id}}:
        print(f"User: {name}, ID: {user_id}")
    case {"status": 404}:
        print("Not found.")
    case _:
        print("Unhandled response.")
#  the match case consist of three main entities:

# nested match statement
command = ("upload", {"file": "report.pdf", "size": 2048})

match command:
    case ("upload", {"file": filename, "size": size}):
        if size > 1000:
            print(f"Uploading large file: {filename}")
        else:
            print(f"Uploading small file: {filename}")
    case ("delete", {"file": filename}):
        print(f"Deleting {filename}")
    case _:
        print("Unknown command")
#  the match case consist of three main entities:














































