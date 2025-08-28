a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
c=input("Enter an operation: ")

if c=="+":
    print(a+b)
elif c=="-":
    print(a-b)
elif c=="/":
    if b!=0:
        print(a/b)
    else:
        print("Error")
elif c=="*":
    print(a*b)
else:
    print("Error")