x=int(input("Enter the 1st operand>\t"))
y=int(input("Enter the 2nd operand>\t"))
op=input("Enter Operator(+,-,*,/)>\t")
while True:
    if op=="+":
        print(x+y)
    elif op=="-":
        print(x-y)
    elif op=="*":
        print(x*y)
    elif op=="/":
        print(x/y)
    else:
        break