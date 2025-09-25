fruits=['apple','banana','orange','grapes']
fruits=input("Enter a fruit name: ")
if (fruits=='mango'):
    print(f"{fruits} is present")
else:
    print(f"{fruits} is not present")


fruits=['apple','banana','mango']
if 'grapes' in fruits:
    print("grapes are in list")
else:
    print("grapes are not in the list")