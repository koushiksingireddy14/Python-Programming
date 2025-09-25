score=95
if score > 90:
    print("Excellent! You've earned an A.")
          
# 2. The IF-ELSE statement
num = 17
if num % 2 == 0:
    print("even")
else:
    print("odd")


score=78
if score>90:
    grade="A"
elif score>80:
    grade="B"
elif score>70:
    grade="C"
elif score>60:
    grade="D"
else:
    grade="F"

print(" The IF-ELSE statement")
print(f"A score of {score} gets a grade of {grade}.")
print(f"A score of " +str(score)+" gets a grade of "+grade+".")

# # 4.Nested IF-ELSE statement
num = 78
if num>0:
    if num>25:
        if num>50:
            if num>75:
                print("The Nested IF-ELSE statement")
                print(f"{num} is greater than 75.")
else:
    print("The Nested IF-ELSE statement")
    print(f"{num} is not greater than 75.")