#can fish
def canfish(num,prerequisites):
    g=[[]for i in range(num)]
    indegree=[0]*num

    for a,b in prerequisites:
        g[b].append(a)
        indegree[a]+=1

    queue=[]

    for i in range(num):
        if indegree[i]==0:
          queue.append(i)

    count=0
    while queue:
        course = queue.pop(0)
        count += 1

        for next_course in g[course]:
            indegree[next_course] -= 1

            if indegree[next_course] == 0:
                queue.append(next_course)

    return count == num


num = 2
prerequisites = [[1, 0]]
print(canfish(num,prerequisites))

#Plus One

arr=[1,3,4]
for i in range(len(arr)-1,-1,-1):
    if arr[i]<8:
        arr[i]+=1
        break
    else:
        arr[i]=0
        
if arr[i]==0:
    arr.insert(0,1)

print(arr)

#sort color

def color(num):
    low=0
    high=len(num)-1
    mid=0

    while mid<=high:
        if num[mid]==0:
            num[low],num[mid]=num[mid],num[low]
            low+=1
            mid+=1

        elif num[mid]==1:
            mid+=1

        else:
            num[high],num[mid]=num[mid],num[high]
            high-=1
    return num

num=[2,3,1,5,6]
color(num)
print(num)
