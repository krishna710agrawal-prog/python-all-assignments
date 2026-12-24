# write a lambda function using filter that accepts a list of number and print the list of even numbers 
evenchecker = lambda X:X % 2 == 0 

def main():
    size = int(input("enter number of elements in the list :  "))
    list1=[]
    print("start entering elements.....")
    for i in range(size):
        list1.append(int(input( )))
    
    print("original list from the user :",list1)


    even_list = list(filter(evenchecker,list1))
    print("even number created list is : ", even_list)




if __name__ == "__main__":
    main()