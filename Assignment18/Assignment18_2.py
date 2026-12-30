# write a program that accepts n numbers from user and store it in list return max  of all the elements from the list
def listmax():
    size = int(input("Enter number of elements : "))
    list1 = []

    for i in range(size):
        list1.append(int(input("Enter element : ")))

    maxelement = max(list1)

    return list1, maxelement

original, maximum = listmax()

print("Original list is :", original)
print("Maximum element is :", maximum)

