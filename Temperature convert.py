"""Temperature Convert"""
print(__doc__)
# asking from user for temp convert
temp=input("Do you want to convert Temperature from Celcius to Fahrenheit:")
# conevrting temp
if temp=="yes":
    temp1=int(input("Enter the temperature:"))
    print(f"{temp1} is {(temp1*9/5)+32} Fahrenheit")
else:
    print("invalid input")