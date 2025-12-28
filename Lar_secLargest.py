import sys
n=int(input("Enter the value of n:"))
A=[]
for i in range(n):
    A.append(int(input()))
print(f"Enter list is {A}")
A=list(set(A)) #removes duplicates
A.sort()
if(len(A))<2:
    sys.exit(f"second largest element present and largest element is :{A(max)}")
largest=A[-1]
sec_largest=A[-2]
print(f"Largest element is {largest} and second largest element is {sec_largest}")
