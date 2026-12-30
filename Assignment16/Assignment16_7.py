# write a program which contains one function that accept one number from the user and return true if number is divisible by 5 otherwise return false


def CheckNum(No):
    if (No % 5 == 0):
        return True
    else:
        return False
    
x = int(input("enter the number : "))
print(CheckNum(x))