# write a program which display first 10 even numbers on screen

def printeven():
    result = " "
    for i in range(2,21,2):
        if (i % 2 == 0):
            result = result + str(i) + " "
    return result


print(printeven())
