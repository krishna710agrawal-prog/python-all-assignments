#write lambda function using filter which accepts list of number and return list of numbers divisible by both 3 and 5

check_divisible = lambda x : ((x % 3 == 0) and (x % 5 == 0 ))

def main():
    size = int(input("enter size:"))
    list1 = []

    print("start entering elements :")

    for i in range(size):
        list1.append(int(input()))

    print("original list :",list1)

    modified_list = list(filter(check_divisible,list1))

    print("sorted modified list is :",modified_list)

if __name__ =="__main__":
    main()