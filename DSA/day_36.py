

#Hindex
def index(cit):
    cit.sort(reverse=True)
    h=0
    for i in range(len(cit)):
        if cit[i]>=i+1:
            h+=1
        else:
            break
    return h
cit=[1,2,3,4,5]
print(index(cit))

