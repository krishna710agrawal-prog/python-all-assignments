# write a program which accepts number from user and check whether that number is positive , negative or zero

def CheckNum(no):
    if(no > 0):
        return "positive"
    elif( no < 0):
        return "negative"
    else:
        return "zero"
    
No = int(input("enter the number : "))
print(CheckNum(No))