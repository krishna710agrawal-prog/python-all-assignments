# write a lambda function which returns true if the number is even and false when the number is odd

A = int(input("enter the number  :   "))

result = lambda A: True if(A%2==0) else False

print("result is :", result(A))