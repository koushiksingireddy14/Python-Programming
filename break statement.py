for number in range(1,10):
    if number == 5:
        print("Breaking the loop at number 5")
        break
print("Number:",number)

numbers=[1,3,7,18,5,8]

for num in numbers:
    if num%2==0:
        print(f"First even number found: {num}")                       
        break
    print(num)
else:
    print("The even number not found: {num}")
