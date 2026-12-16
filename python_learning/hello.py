# print("Welcome to Python Learning")
# print("Welcome to Gen-AI")
from os import name
from traceback import print_tb


print("10" + "20")

print(10 + int("20"))  # 30
print(str(10) + "20")  #1020

name="Rahul"
age =24
marks=85.5 # floating-point number
is_placed= False

print(name)
print(is_placed)

user_questions = "What is Gen-AI"
print(user_questions)


# Tuples

point=(10,20)
print(point[0])

print(len(point))


# TYPE CONVERSION




# OPERATORS

a=10
b=5

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)# power rep


print("LOGICAL OPERATOR")

a=25
has_Certificate= True

print(age <=1 and has_Certificate)
print(age>=18 or has_Certificate)
print(not has_Certificate)


# Conditional Statements

marks= int(input("Enter your marks" ))

if marks >=90:
    print("Grade A")

elif marks >= 75:
    print("Grade B")

else:
    print("Fail")



num=int(input("Enter a number"))
if(num % 2 == 0):
    print(f"{num} is even")
else:
    print(f"{num} is odd")


for i in range(1, 7):
    print(i)


cnt =1
while cnt <= 5:
    print(cnt)
    cnt=cnt+1