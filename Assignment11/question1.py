# write a program that accepts a number and check whether it is prime or not

A = int(input("enter a number to check : "))
count = 0
for i in range(1,A+1):
    if A % i == 0:
        count = count +1
    
if count == 2:
    print("prime")
else:
    print("not prime")