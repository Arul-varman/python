#functions without return
def add(a,b):
    print(a+b)
add(1,2)

def greet(name):
    """this is a greeting"""
    print(f"Hello,{name}")
greet("John")
print(greet.__doc__) #it prints the above greeting message inside triple quotes

#function with return
def greet1(name):
    """this is a greeting"""
    return f"Hello,{name}"
print(greet1("sam"))

#no parameter no return value
def myfun():
          print("hello")

#with parameter no return value
def myfun2(name1,name2):
    print("hello",name1,name2)
myfun2("rada","sam")

#with parameter with return value
def myfun3(name1,name2):
    return "hello",name1,name2
print(myfun3("rada","sam"))

#no parameter with return value
def myfun4():
    return 10
print(myfun4())



