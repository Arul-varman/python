a=10
print(a)
#del a
print(a) # after delete,if u are trying to access it shows NameError and it is eligible for garbage collector,but we cant access it
print(id(a))

b=None #it is eligible for garbage collector,but we can access it
print(b)

c="Arul"
print(c)
del c #We can delete a variable which are pointing to immutable objects.

del c[2]  #But we cannot delete the elements present inside that immutable object.