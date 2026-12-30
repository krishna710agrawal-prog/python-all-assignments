# write a program which accepts a number from user and return addition of digits in that number

def digitsum(no):
    sum = 0
    
    for i in range(len(no)):
        sum = sum + (int(no[i]))

    return sum

x = (input("enter the number : "))
print(digitsum(x))