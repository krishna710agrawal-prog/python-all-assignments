#write a program which accepts one number and display below pattern

def numpattern(no):
    for i in range(1,no+1):
        for j in range(1,no+1):
            print(j ,end =" ")
        print()

x = int(input("enter the number : "))
print(numpattern(x))