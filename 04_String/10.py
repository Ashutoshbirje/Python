# str=input("Enter string to check palindrome: ")
# flag=True
# for i in range(len(str)//2+1):
#     if str[i]!=str[len(str)-i-1]:
#         flag=False
#         print('The string is not a palindrome')
#         break
# if flag:
#     print("The string is a palindrome")
    

str=input("ENter ")
start=0
end=len(str)-1
flag=True
while (start<=end):
    if (str[start]!=str[end]):
     flag=False
     break
    start+=1
    end-=1

if flag==True:
   print("YES")
else :
   print("NO")
   