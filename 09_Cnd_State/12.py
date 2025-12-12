temp=float(input("Enter temperature: "))
print("Choose an option for conversion")
print("(Press 1) Celsius->Fahrenheit)")
print("(Press 2) Fahrenheit->Celcius")
b=int(input("Enter your choice: "))
match b:
    case 1:
        res=(temp*(9/5))+32
        print("The temperatur in Fahrenheit is",res)
    case 2:
        res=(temp-32)*(5/9)
        print("The temperature in Celcius is",res)
    case _:
        print("Invalid Input")
