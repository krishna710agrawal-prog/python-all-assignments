# write a program that takes a number and prints all the off numbers upto that number

A = int (input(" Enter the Number :"))

for i in range(1,A+1):
    if (i % 2 != 0):
        print(i)