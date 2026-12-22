"""Calculator"""
print(__doc__)
# getting numbers from users
num1=int(input("Enter First Number:"))
num2=int(input("Enter Second Number:"))
# list of arithematic operators
print("There are the arithmetic operators")
list=["Addition","Subtraction","Multiplication","Division","Floor Division","Modulus(Remainder)","Exponentiation"]
for i,j in enumerate(list, start=1):
    print(f" {i}.{j}")

# asking from user what the user wants to do
Choice = int(input(
    "For single operation choose a number (1-7),"
    "or for all operations press any number except (1-7):"
))
# now if-elif-else to perform operations meeting user needs
if Choice==1:
    print(f"Addition is {num1} + {num2} = {num1+num2}")
elif Choice==2:
    print(f"Subtraction is {num1} - {num2} = {num1-num2}")
elif Choice==3:
    print(f"Multiplication is {num1} * {num2} = {num1*num2}")
elif Choice==4:
    print(f"Division is {num1} / {num2} = {num1/num2}")
elif Choice==5:
    print(f"Floor Division is {num1} // {num2} = {num1//num2}")
elif Choice==6:
    print(f"Modulus(Remainder) is {num1} % {num2} = {num1%num2}")
elif Choice==7:
    print(f"Exponentiation is {num1} ** {num2} = {num1**num2}")
else:
    print(f"Addition is {num1} + {num2} = {num1+num2}")
    print(f"Subtraction is {num1} - {num2} = {num1-num2}")
    print(f"Multiplication is {num1} * {num2} = {num1*num2}")
    print(f"Division is {num1} / {num2} = {num1/num2}")
    print(f"Floor Division is {num1} // {num2} = {num1//num2}")
    print(f"Modulus(Remainder) is {num1} % {num2} = {num1%num2}")
    print(f"Exponentiation is {num1} ** {num2} = {num1**num2}")