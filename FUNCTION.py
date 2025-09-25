# Functions:
def greet():
    print("Welcome to python function")
greet()

# Passing parameter:
def greet_user(name):
    print("Hello,",name)
greet_user("Hero")

# Argument type:
#a) Positin Argument
def add(a,b):
    print("sum is:", a+b)
add(5,10)

# Keyword Argument:  
def introduce(name,age):
    print(f"My name is {name} and i am {age} years old")
introduce(name="Koushik",age=18)

#b) Default Argument
def greet(name="Guest"):
    print("Hello,",name)
greet()
greet("Sai ram")

#Scope of Variable:
x=100
def func():
  y=50
  print("Inside function, x=",x)
  print("Inside function, y=",y)
print(x)