# write a program that accepts n numbers from user and store it in the list return addition of all prime numbers from the list  (in main file (this one) inside the function List prime) and chkprime() in MarvellousNum  as user defined module that checks prime number and get the addition


import MarvellousNum
def Listsum():
    size = int(input("enter the size of the list : "))
    list1 =[]
    for i in range(size):
        list1.append(int(input("enter list element : ")))

    print("original list elements :",list1)

    sum = 0
    for no in list1:
        if(MarvellousNum.chkPrime(no) == True):
            sum = sum + no
    return sum
ret = Listsum( )
print("the addition of prime numbers from the list is :",ret)