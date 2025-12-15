n=int(input("Enter a number:"))
count=0
if(n==0):
    count=1
while(n>0):
    n=n//10
    count+=1
    print(count)
print("Number of digits in the number is :",count)
