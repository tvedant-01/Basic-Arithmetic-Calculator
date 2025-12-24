
#Calculator..................

#Defining Functions
import math
import operator 
from functools import reduce
# Fuction for taking multiple numbers from the user
def user_numbers():
    numbers=[]
    while True :
        entry=input("Enter a number(or type 'Done' to finish) : ")
        if entry.lower() == "done" :
            break
        try:
            numbers.append(float(entry))
        except ValueError:
            print("Unsupported Format! , Please enter a numeric value / Done")    
    return numbers  
# Functions for Mathematic calculations
def Addition(numbers):
    return reduce(operator.add, numbers)

def Subtraction(numbers):
    return reduce(operator.sub, numbers)

def Multiplication(numbers):
    return reduce(operator.mul,numbers)

def Division(numbers):
    try:
        result = numbers[0]
        for n in numbers[1:]:
            result /= n
        return result
    except ZeroDivisionError :
        return "Division by zero is not defined!!"

def Modulus(a,b):
    try:
        return a%b
    except ZeroDivisionError:
        return "Division by zero not allowed"

def Power(numbers):
    try:
        return reduce(operator.pow,numbers)  
    except Exception :
        print("Value Too Large")  

def Floor_Division(a,b):
    try:
        return a//b
    except ZeroDivisionError:
        return "Division by zero not allowed"

def Square_Root(num):
    return math.sqrt(num)

def log(num):
    b=10
    try:
        return math.log(num,b)
    except Exception :
        print("Unsupported Format of Value(use value greater than 0)" )

def Factorial(num):
    if not num.is_integer() or num < 0:
        return "Factorial only defined for non-negative integers"
    return math.factorial(num)

def Exponential(num):
    return math.exp(num)

def Trigo(angle):
    try:
        results= {
            "sin":math.sin(angle), 
            "cos":math.cos(angle), 
            "tan":math.tan(angle), 
            "arctan":math.atan(angle) 
        }
        if -1 <= math.sin(angle) <= 1:
            results["arcsin"] = math.asin(math.sin(angle))
        if -1 <= math.cos(angle) <= 1:
            results["arccos"] = math.acos(math.cos(angle))
        return results
    except ValueError as e :
        return str(e)

# Main Layout Of Calculator
 
print("MY DIGITAL CALCULATOR".center(50,"^"))

print("Welcome to the world of mathematics".center(50,"^"))

while True:      # Taking while loop as to be in loop if user wants to do multiple calculations.


    print('''
        Choose your desired operation (Only for two numbers)
        1. Addition         2. Subtraction    3. Multiplication      4. Division
        5. Get Remainder    6. Power          7. Get Quotient        8. Square Root
        9. Logarithmic Function               10. Factorial          11. Exponential Function
        12. Trignometry     13. See History       14.Quit            15. Clear History
        ''')
    print(
        '''
        Note that operations from 1 to 4 and 6 is for multiple numbers
        5 and 7 is applicable only for two numbers
        8 to 12 can take only one number''')

    # Asking user for his/her desired operation

    choice = input("Enter choice between 1 to 15 : ")
    
    # Criteria for Each choices added and their output
    f= open('history.txt','a')
    if choice == "1" :
            numbers= user_numbers()
            result=f"The Addition of {numbers}  is {Addition(numbers)}" 
            print(result)
            f.write(result+"\n")
    elif choice == "2" :
            numbers= user_numbers()
            result=f"The Subtraction of {numbers}  is {Subtraction(numbers)}" 
            print(result)
            f.write(result+"\n")
    elif choice == "3" : 
            numbers= user_numbers()
            result=f"The Multiplication of {numbers} is {Multiplication(numbers)} "  
            print(result)
            f.write(result+"\n")

    elif choice == "4" :
            numbers= user_numbers()
            result= f"The Division of {numbers} is {Division(numbers)} "  
            print(result)
            f.write(result+"\n")
    elif choice == "5" :
            a=float(input("Enter 1st number : "))
            b=float(input("Enter 2nd number : "))
            result=f"The Remainder of {a} and {b} is {Modulus(a,b)} " 
            print(result)
            f.write(result+"\n")

    elif choice == "6" :
            numbers= user_numbers()
            result=f"The Power of {numbers} is {Power(numbers)} "
            print(result)
            f.write(result+"\n")

    elif choice == "7" :
            a=float(input("Enter 1st number : "))
            b=float(input("Enter 2nd number : ")) 
            result=f"The Quotient of {a} and {b} is {Floor_Division(a,b)}" 
            print(result)
            f.write(result+"\n")

    elif choice == "8" :
            num=float(input("Enter a number : "))
            result=f"The Square Root of {num}  is {Square_Root(num)}"
            print(result)
            f.write(result+"\n")

    elif choice == "9" :
            num=float(input("Enter a number : "))
            result=f"The Log of {num}  is {log(num)}" 
            print(result)
            f.write(result+"\n")

    elif choice == "10" :
            num=float(input("Enter a number : "))
            result=f"The Factorial of {num}  is {Factorial(num)}" 
            print(result)
            f.write(result+"\n")

    elif choice == "11" :
            num=float(input("Enter a number : "))
            result=f"The Exponential of {num}  is {Exponential(num)}" 
            print(result)
            f.write(result+"\n")

    elif choice == "12" :
            angle=math.radians(float(input("Enter the angle : ")))
            result=f"The Value of {angle}  is {Trigo(angle)}" 
            print(result)
            f.write(result+"\n")
    elif choice == "13":
            a= open('history.txt','r')
            tt=a.read()
            print(tt)
    elif choice == "14":
            print("Exiting Calculator... Goodbye!")
            break
    elif choice=="15":
        confirm=str(input("Are you sure you want to delete the history? (Yes/No):"))
        if confirm.lower()=="yes":
            f= open('history.txt','w')
            f.truncate(0)
            print("History Cleared Successfully...\n")
        else:
            print("History deletion cancelled.\n")     
        continue
    else:
        print('''
            Invalid input!!!
            Please enter choice between 1 to 15 ''')  
        continue
    f.close()


# Calculator completed.......................    