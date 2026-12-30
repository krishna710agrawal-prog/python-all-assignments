# write a program which accepts number from user and print that number of "*" on screen

def printstar(no):
    result = " "
    for i in range(1,no+1):
        result = result + " * "
    return result
    

x = int(input("enter the number: " ))

print(printstar(x))