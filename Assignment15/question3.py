# write a lambda function using filter that accepts a list of number and print the list of odd numbers
check_odd = lambda X: X % 2 != 0

def main():
    size = int(input("enter the size of list : "))
    list1=[]
    print("start entering the elements....")
    for i in range(size):
        list1.append(int(input( )))

    print("original list is :",list1)

    odd_list = list(filter(check_odd,list1))

    print("modified list with odd values :",odd_list)

if __name__ =="__main__":
    main()