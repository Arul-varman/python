a=5
if a%2==0:
    print("a is even")
else:
    print("a is odd")

name=input("Enter your name:")
if name=="sam":
    print("name is sam")
else:
    print("name is not sam")

#if..elif...else
name=input("Enter the name:")
if name=="sam":
    print("name is sam")
elif name=="arjun":
    print("name is arjun")
elif name=="jonathan":
    print("name is jonathan")
else:
    print("name not found")

#nested if
m=int(input("Enter your number:"))
if m>0:
    if m%2==0:
        print("number is positive and even")
    else:
        print("number is positive and odd")
else:
        print("number is negative ")

