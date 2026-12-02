from math import floor,ceil
def indexSort(a):
    b = {}
    d = {}
    p = []
    largest = 0
    result = []
    sum = 0
    count = 0
    dup = 0
    set = 10
    assigned = False
    for i in a:
        d[int(i)] = -1
        i = int(i)
        sum+=abs(i)
        count+=1
    for i in a:
        d[int(i)]+=1
    while(assigned == False):
        assigned = True
        smallest = (int(a[0])/sum)*set
        for i in a:
                i = int(i)
                index = (i/sum)*set
                if floor(index) == 0 and i != 0:
                    set*=10
                    assigned = False
                    b = {}
                    break
                index = floor(index)
                if index < smallest:
                    smallest = index
                b[i] = index
    for i in b:
        b[i] = b[i]-smallest
        if b[i] == 0:
            result.append(i)
            b[i] = -1
            if d[i]!=0:
                for j in range(d[i]):
                    largest+=1
                    result.append(i)
    n = 0
    while(largest != count - 1):
        for i in b:
            if b[i] != -1:
                if b[i]/2 > largest:
                    b[i] = b[i]/2
                    if type(b[i]) == float:
                        b[i] = ceil(b[i])
                else:
                    b[i] = largest + 1
            if b[i] == largest + 1:
                    b[i] = -1
                    j = 0
                    if p != []:
                        p.append(i)
                        if p[-1]<i:
                            pass
                        else:
                            j = len(p) - 1
                            while(p[j]<p[j-1] and j>0):
                                p[j-1],p[j] = p[j],p[j-1]
                                j-=1
                    else:
                        p.append(i)
        for i in p:
            if d[i]!=0:
                for j in range(d[i]+1):
                    result.append(i)
                    largest+=1
            else:
                result.append(i)
                largest+=1
        p = []
        n+=1
    return result