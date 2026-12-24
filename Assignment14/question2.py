# write a lambda function that accepts a number and returns the square of that number

A = int(input("enter the number :  "))

cube = lambda A: A ** 3

print(" the  cube of ",A, " is ",cube(A))