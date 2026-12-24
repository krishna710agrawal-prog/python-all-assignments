# write a lambda function which takes two numbers and print the maximum among them

# A = int(input("enter the first number "))
# B = int(input("enter the second number "))

# maximum = lambda A,B: max(A,B)

# print("the greatest is ", max(A,B))


# alternative code without using max()

X = int(input("enter the first number "))
Y = int(input("enter the second number "))

greatest = lambda X,Y: X if (X>Y) else Y
print(greatest(X,Y))