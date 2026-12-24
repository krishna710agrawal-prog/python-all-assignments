# write a program that takes one number and prints factorial of that number

A = int (input(" Enter the Number :"))

fact = 1
for i in range(1,A+1):
    fact = fact * i

print(" Factorial is :", fact)