try:
    f=open("data.txt")
except Exceptionas e:
    print("Error:",e)
finally:
    print("File handling attempted")