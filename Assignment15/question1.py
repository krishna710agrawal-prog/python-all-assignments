# write a lambda function using map() function which accepts a list of numbers and returns a list of square of each number
def main():

    size = int(input("enter the number of elements you want to insert : "))
    print( "enter elements .....")
    list1 = [ ]
    for i in range(size):
        
        list1.append(int(input()))

    print(list1)

    square_list = list(map(lambda x: x*x ,list1))

    print("original list is : ",list1)
    print("squared list is : ",square_list)


if __name__ == "__main__":
    main()