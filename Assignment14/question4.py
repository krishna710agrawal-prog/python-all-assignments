# write a lambda function that takes two numbers and print the minimum number

A = int(input("enter the first number "))
B = int(input("enter the second number "))

minimum = lambda A,B: min(A,B)

print("the minimum number is ",min(A,B))