# write a lambda function which returns false when the number is odd else true

X = int(input("enter the number :  "))

odd = lambda X: True if(X % 2 !=0) else False


print("Result is :",odd(X))