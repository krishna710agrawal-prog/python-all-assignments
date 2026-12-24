# accept grade and print the class as per the condition

Marks = int(input("enter the marks : "))
if (Marks >= 75):
    print("Distinction")

elif(Marks < 75 and Marks >=60):
    print("first class")

elif(Marks < 60 and Marks >=50):
    print("second class")

elif(Marks <=50):
    print("fail")