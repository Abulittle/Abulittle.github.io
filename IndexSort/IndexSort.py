from math import floor
a = list(input("Enter the list of elements>>").split())
b = {}
c = {}
e = {}
result = []
sum = 0
count = 0
smallest = 0
for i in a:
    result.append('0')
    i = int(i)
    sum+=i
    count+=1
for i in a:
    b[(int(i)/sum)*count] = i
smallest = sum + 1
for i in b:
    d = floor(i)
    if d not in c.keys():
        c[d] = b[i]
    elif d in c.keys():
        if b[i] > c[d]:
            while(d in c.keys()):
                d+=1
        else:
            while(d in c.keys()):
                d-=1
        c[d] = b[i]
    if smallest > d:
        smallest = d
for i in c:
   e[i+abs(smallest)] = c[i]
print(e)