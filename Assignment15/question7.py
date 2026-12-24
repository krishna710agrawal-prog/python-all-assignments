# write a lambda function using filter () that accepts a list of string and returns a list of string having length greater than 5

size_check = lambda str1: str1 if(len(str1)>5) else None

def main():
    size = int(input("enter list size :"))
    list1 =[]

    print("start entering the list elements...")
    for i in range(size):
        list1.append(input( ))
    print("list is :",list1)

    filtered_list =list(filter(size_check,list1))
    print("list after filtering",filtered_list)


if __name__ == "__main__":
    main()

