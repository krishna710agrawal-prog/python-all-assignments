# write a program that accepts n numbers from user and store it in list return addition of all the elements from the list
def listsum():
    size = int(input("enter number of elements :"))
    list1 = []
    for i in range(size):
        list1.append(int(input("enter element:")))

    sum = 0
    for no in list1:
        sum = sum + no

    return "Addition of list element is :",sum

print(listsum())