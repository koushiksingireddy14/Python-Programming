
#1
a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
def mul_number(a,b):
    print(a*b)
mul_number(a,b)
#2
number=int(input("Enter a number:"))
def check_even_or_odd(number):                           
    if number%2==0:
        print("Even")
    else:
        print("odd")
check_even_or_odd(number)
#5
def reverse_string(name):
    print(name[::-1])
reverse_string("HELLO")

#4
a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
c=int(input("Enter a number:"))
def largest_of_three(a,b,c):
   if a>=b and b>=c:
       print({a})
   elif b>=a and b>=c:
       print({b})
   else:
       print({c})
largest_of_three(a,b,c)

#3
n1=int(input("Enter number: "))
def factorial(n):
    result=1
    for i in range(1,n+1):
        result*=i
    return result
print(factorial(n1))

#6
name=input("Enter your name: ")
def count_vowels(name):
    vowels="aeiouAEIOU"
    count=0
    for char in name:
        if char in vowels:
            count+=1
    return count
print(count_vowels(name)) 