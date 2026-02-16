str1="Welcome "
str2=" Python"
str3=str1+str2
print(str3)
print(str1*3)

#print string through while loop(forward direction)
s="Welcome to python"
n=len(s)
# i=0
# print("forward direction")
# while i<n:
#     print(s[i])
#     i+=1

#print string through reverse direction(while)
print("reverse direction")
i=-1
while i>=-(n):
    print(s[i])
    i=i-1

#print string through for loop(forward direction)
print("forward direction")
for x in s[::]:
    print(x)

#print string through reverse direction(for)
print("reverse direction")
for x in s[::-1]:
    print(x)

