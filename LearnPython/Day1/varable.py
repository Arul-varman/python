a=10
b=20.4
c='this is python'
d='a'

e,f,g,h=11,20.5,'java','c'

i=j=40
print(a,type(a))
print(b,type(b))
print(c,type(c))
print(d,type(d))

print(e,type(e))
print(f,type(f))
print(g,type(g))
print(h,type(h))
print(i,type(i))

#swapping data inside variable using temporary variable
k,l=5,8
print(k,l)
temp=k
k=l
l=temp
print(k,l)

#swapping data inside variable using + and -
m,n=10,20
print(m,n)
m=m+n
n=m-n
m=m-n
print(m,n)

#swapping data inside variable using single line tuple
o,p=3,4
print(o,p)
o,p=p,o
print(o,p)

