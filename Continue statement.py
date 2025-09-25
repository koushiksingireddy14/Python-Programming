for number in range(1,6):
    if number==3:
        print("Skipping number 3")
        continue
    print("Number:",number)



for number in range(-8,6):
    if number<0:
        print("Skipping Number:",number)
        continue
    print("Number:",number)



for number in range(1,30):
    if number%3==0:
        print("Skipping number:",number)
        continue
    print("Number:",number)