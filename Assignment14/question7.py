# write a lambda function which take a number and returns true if number is divisible by 5

A = int(input("enter the number :   "))

divisible = lambda A: True if (A % 5 == 0) else False

print("the output is :",divisible(A))