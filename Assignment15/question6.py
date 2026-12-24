## write a lambda function using reduce() that accepts a list of number and print the minimum element

import functools
check_min = lambda x,y : y if(x>y) else x

def main():
    size = int(input("enter the list size :"))
    list1 = []
    for i in range(size):
        list1.append(int(input( )))

    print("original list :",list1)


    minimum = functools.reduce(check_min,list1)

    print("the minimum element from the list is :", minimum)

if __name__ =="__main__":
    main()