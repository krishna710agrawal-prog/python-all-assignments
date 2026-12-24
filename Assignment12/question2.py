# write a program that accepts a number and print its factors 

No = int(input("enter the number :  "))

for i in range(1,No+1):
    if (No % i == 0):
        print(i)