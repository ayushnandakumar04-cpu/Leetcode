#Jewels and Stones
def numjewelsstone(jewel,stone):
    count=0

    for s in stone:
        if s in jewel:
            count+=1
    return count

jewel="aAB"
stone="aABbbbb"
print(numjewelsstone(jewel,stone))

#Merge Strings Alternately

def merge(w1,w2):
    r=""
    i=0

    while i<len(w1) or i<len(w2):
        if i<len(w1):
            r+=w1[i]
        if i<len(w2):
            r+=w2[i]
        i+=1  
    return r
w1="ABC"
w2="abc"
print(merge(w1,w2))

#Summary Ranges	

def summary(num):
    r=[]
    i=0

    while i<len(num):
        start=num[i]

        while i+1<len(num) and num[i + 1] == num[i]+1:
            i+=1
        end=num[i]

        if start==end:
            r.append(str(start))
        else:
            r.append(str(start)+"->"+str(end))
        i+=1
    return r

num=[0,1,2,3,4,5,6]
print(summary(num))