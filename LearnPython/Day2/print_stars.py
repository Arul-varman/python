#rigth angle triangle stars
n=int(input("Enter a number"))

for i in range(1,n+1):     #outer loop->rows
    for j in range(1,i+1):
        print("*",end="")
    print()