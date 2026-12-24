# write a lambda function which takes two inputs and print addition

A = int(input("enter the first number :"))
B= int(input("enter the second number :"))

Addition = lambda A,B: A+B

print("the Addition is :",Addition(A,B))