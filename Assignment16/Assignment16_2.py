# write a function name ChkNum() which accept one number as paramter and print even number if number is even otherwise odd number on console

def ChkNum(no):
    if no % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"
    
x = int(input("enter the number : "))
print(ChkNum(x))
