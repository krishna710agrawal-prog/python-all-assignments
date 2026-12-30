## write a program that accepts n numbers from user and store it in list and return the frequence of one number accepted from the user 


def listsum():
    size = int(input("enter number of elements :"))
    list1 = []
    for i in range(size):
        list1.append(int(input("enter element:")))

    num = int(input ("enter number to count the frequency : "))
    count = 0
    for no in list1:
        if no == num:
            count = count + 1

    return "the element",num,"appeared",count,"times "

print(listsum())