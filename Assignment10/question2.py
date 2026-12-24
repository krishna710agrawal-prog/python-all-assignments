# write a program that accepts a number and print the sum of n natural numbers upto that number

A = int (input(" Enter the Number :"))
sum = 0
for i in range (1,A+1):
    sum = sum + i

print(" sum  is :", sum)