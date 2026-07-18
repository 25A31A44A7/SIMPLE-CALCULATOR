print("====SIMPLE CALCULATOR====")
print("1.ADDITION")
print("2.SUBTRACTION")
print("3.MULTIPLICATION")
print("4.DIVISION")

choice=int(input("ENTER YOUR CHOICE:"))
num1=float(input("ENTER YOUR FIRST NUMBER:"))
num2=float(input("ENTER YOUR SECOND NUMBER:"))

if choice==1:
    print("ADDITION OF NUMBERS:",num1+num2)
elif choice==2:
    print("SUBTRACTION OF NUMBERS:",num1-num2)
elif choice==3:
    print("MULTIPLICATION OF NUMBERS:",num1*num2)
elif choice==4:
    if num2!=0:
        print("DIVISION OF NUMBERS:",num1/num2)
    else:
        print("===COULD NOT PERFORM DIVISION=== ")
else:
    print("====INVALID OPTION====")
