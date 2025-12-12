str=input("Enter string to count number of vowels in the string: ")
cnt=0
for i in range(len(str)):
    if str[i]=='a' or str[i]=='e' or str[i]=='i' or str[i]=='o' or str[i]=='u':
        cnt+=1
print(f"The number of vowels are {cnt}")