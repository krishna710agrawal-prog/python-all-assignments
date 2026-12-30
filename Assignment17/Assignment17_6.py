# write a program which accept one number and display below pattern

def patternprint(no):
    for i in range(no,0,-1):
        print( " * "*i)

x = int(input("enter the number : "))
patternprint(x)
