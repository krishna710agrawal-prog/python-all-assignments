# write a lambda function using reduce() that accepts a list of number and print the product of all the elements
import functools as ft

mult = lambda x,y : x * y

def main():
    size = int(input("enter the size of list : "))
    list1 = []

    print("start entering the elements ....")
    for i in range(size):
        list1.append(int(input( )))

    print("original list is :",list1)

    List_mul = (ft.reduce(mult, list1))

    print("multiplication of list elements is :", List_mul)


if __name__ =="__main__":
    main()