#1


mark = int(input("enter your mark: "))

if mark >= 90:
    print("Grade A")

elif mark >= 75:
    print("Grade B")

elif mark >= 50:
    print("Grade C")

else:
    print("Fail")




#2


username = input("Enter username: ")
password = input("Enter password: ")

if username == "Deebak":
    if password == "46":
        print("LOgin successful")
    else:
        print("incorrent password")
else:
    print("invalid username")



#3



a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

op = input("Enter operator (+, -, *, /): ")

match op:
    case "+":
        print("Addition: ", a + b)
    case "-":
        print("Subtraction: ", a - b)
    case "*":
        print("Multiplication: ", a * b)
    case "/":
        print("Division: ", a / b)
    case _:
        print("Invalif operator")
    
