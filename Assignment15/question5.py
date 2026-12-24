# write a lambda function using reduce() that accepts a list of number and print the maximum element
import functools
check_max = lambda x,y : x if(x>y) else y

def main():
    size = int(input("enter the list size :"))
    list1 = []
    for i in range(size):
        list1.append(int(input( )))

    print("original list :",list1)


    maximum = functools.reduce(check_max,list1)

    print("the maximum element from the list is :", maximum)

if __name__ =="__main__":
    main()