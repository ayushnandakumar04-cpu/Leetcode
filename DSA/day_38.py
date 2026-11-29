#Roman to Integer
def roman(int):
    roman={
        'I':1,
        "II":2,
        "III":3,
        "IV":4,
        "V":5,
        "M":1000
    }
    total=0

    for i in range(len(int)):
        if i+1<len(int) and roman[int[i]]<roman[int[i+1]]:
            total -=roman[int[i]]
        else:
            total+=roman[int[i]]
    return total

int="IVM"
print(roman(int))

#Maximum Number of Balloons

def maxballn(baloon,text):
    count=[]

    for char in set(baloon):
        count.append(text.count(char)//baloon.count(char))
    return min(count)

baloon="baloon"
text="mnhcgbauolreno"
print(maxballn(baloon,text))