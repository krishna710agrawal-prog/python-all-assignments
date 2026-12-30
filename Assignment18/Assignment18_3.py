#same as question two but returns minimum element from the list 


def listmin():
    size = int(input("Enter number of elements : "))
    list1 = []

    for i in range(size):
        list1.append(int(input("Enter element : ")))

    minelement = min(list1)

    return list1, minelement

original, minimum = listmin()

print("Original list is :", original)
print("Minimum element is :", minimum)
