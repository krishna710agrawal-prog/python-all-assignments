# what is the difference between a=10 b=10 and a=[10],b=[10] explain using id()

a=10
#normal integer variable
print(id(a))


x=[10]
#list consisting of one element
print(id(x))

