#Merge Intervals
def merge(interval):
    interval.sort()
    res=[]
    for start,end in interval:
        if not res or start>res[-1][1]:
            res.append([start,end])
        else:
            res[-1][1]=max(res[-1][1],end)
    return res
interval=[[1,2],[3,4],[6,7],[7,10]]
print(merge(interval))
