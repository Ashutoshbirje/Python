Num=int(input("Enter a number to calculate factorial: "))
for i in range(Num-1,0,-1):
    Num*=i
print(Num) if Num!=0 else print(1)

