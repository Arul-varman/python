#filter function>even or odd
#filter(function,sequence)
from functools import reduce

I=[0,5,10,30,40,50,35]
print(list(filter(lambda x:x%2==0,I)))
print(list(filter(lambda x:x%2!=0,I)))

employees = [{"name":"john","salary":5365},{"name":"sam","salary":4643}]
print(type(employees[1]))
print(type(employees))
print(list(filter(lambda x:x["salary"]<5000,employees)))

#map function
J=[0,5,10,30,40,50,35]
# def double(x):
#     return x*2
# print(list(map(double,J)))
print(list(map(lambda x:x*3,J)))

#convert celsius to farenheit
celcius=[10,20,30,40,50]
print(list(map(lambda c:(c*(9/5))+32,celcius)))

#reduce function
sales=[100,200,300,400,500]
print(reduce(lambda x,y:x+y,sales))

