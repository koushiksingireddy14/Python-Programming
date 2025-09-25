# MAPS:
def square(x):
    return x*x
numbers=[1,2,3,4,5]
squared=list(map(square,numbers))
print(squared)

# FLITER:
def is_even(x):
    return x%2==0
numbers=[1,2,3,4,5,6,7,8,9,10]
even_numbers=list(filter(is_even,numbers))
print(even_numbers)

# REDUCE:
from functools import reduce
def add(x,y):
    return x+y
numbers=[1,2,3,4,5]
sum_numbers=reduce(add,numbers)
print(sum_numbers)