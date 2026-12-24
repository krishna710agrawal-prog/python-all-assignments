# lambda function which accepts two numbers and return multiplication

A = int(input("enter the first number :"))
B= int(input("enter the second number :"))

multiplication = lambda A,B: A * B
print("the Multiplication is ",multiplication(A,B))