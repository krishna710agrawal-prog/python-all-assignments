# write a program which accepts one number  and display below pattern

def pattern(no):
    for i in range(1,no+1):
        print( " * " * no )

x = int(input("enter the number "))
(pattern(x))
    