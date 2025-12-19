Abundant = []
k=0
for i in range(2,28123):
    L=[]
    suma=0
    for j in range(1,i//2+1):
        if(i % j ==0):
            suma += j
    
    if(suma > i):
        k+=1
        Abundant.append(i)

Notneeded =[]
for n in Abundant:
    for nr in Abundant:
        if ((n + nr)  < 28123):
            Notneeded.append(n+nr)
Notneeded = set (Notneeded)

print(str(k)  + '\n')
print(len(Notneeded))

answer =0
for i in range(1,28123):
    if (i not in Notneeded):
        answer = answer + i
print(answer)