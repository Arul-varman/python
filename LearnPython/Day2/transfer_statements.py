#break
cart=[10,23,45,644,43]
for i in cart:
    if i>500:
        print("more than 500")
        break
    print(i)
print("---------------------------------------------")

#continue
cart1=[20,43,75,644,83]
for i in cart1:
    if i>500:
        print("more than 500")
        continue
    print(i)
print("---------------------------------------------")

#pass
cart3=[80,73,95,644,93]
for i in cart3:
    if i>500:
        print("more than 500")
        pass
    print(i)