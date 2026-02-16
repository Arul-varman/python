# #positional argument
# def book_flight(from_city, to_city, departure_date):
#     print(f"From city: {from_city} to city: {to_city} and departure date: {departure_date}")
# book_flight("chennai","trichy","12/12/12")
#
# #keyword arguments
# def greet(name,greetmsg):
#     print(f"Hello, {name} {greetmsg}")
# greet("john","come")
# greet(greetmsg="come",name="john")
#
# #variable length arguments
# def sum(*n):
#     total = 0
#     for x in n:
#         total += x
#         print(n)
#         print(total)
# sum(1,2,3,4,5)
# sum(1,2)
# sum(1,2,3)
#
#
# def order_pizza(size,*toppings):
#     print(f"The size of the pizza is {size} with toppings {",".join(toppings)} ")
# order_pizza("large","pepper","onion")
# order_pizza("small")
#
# def fun(*s,n):
#     for x in s:
#         print(x)
#     print(n)
# fun("a","b","c",n=10)
#
# #keyword variable length argument
# def display(**n):
#     print(n)
#
# display(n1=10,n2=20,n3=30)
#
#
# def create_user(name,age,**additional_info):
#     profile={
#         "name":name,
#         "age":age,
#     }
#     profile.update(additional_info)
#     print("User profile : ",profile)
#
# create_user(name="john",age=20,location="chennai",role="developer")
# create_user(name="john",age=20)

#all types of argument
def funcc(a, b, c=30, *n, **d):
    print(f"a:{a}, b:{b}, c:{c}")
    print(a + b + c + sum(n) + sum(d.values()))
    print("-" * 30)


# Positional arguments
funcc(10, 20)

# Keyword arguments
funcc(b=20, a=10)

# Default argument changed
funcc(20, 10, c=20)

# Variable length positional arguments (*args)
funcc(20, 10, 20, 50, 60, 70)

# Variable length keyword arguments (**kwargs)
funcc(20, 10, d=20, e=4)

