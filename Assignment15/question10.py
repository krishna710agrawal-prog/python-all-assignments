#lambda function using filter which accepts alist of number and returns count of even numbers
even_check = lambda x : (x % 2 == 0)

def main():
    size = int(input("enter list size : "))
    list1 = []
    print("start entering the elements..")

    for i in range(size):
        list1.append(int(input()))

    print("original list:",list1)

    
    modified_list = list(filter(even_check,list1))
    print("the number of even number in the list is ",len(modified_list))

if __name__ =="__main__":
    main()