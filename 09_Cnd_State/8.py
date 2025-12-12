YEAR=int(input("Enter year: "))
if (YEAR%4==0 and YEAR%100!=0) or YEAR%400==0:
    print("It is a leap year.")
else:
    print("It is not a leap year")