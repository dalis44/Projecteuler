n=1
def ProperDivisor(n):
    if(n==10000):
        return 
    L=[]
    for i in range(1,n//2+1):
        if(n%i == 0):
            L.append(i)
    ProperDivisor(n+1)
    print("This is list  for {0}  is {1}" .format(n,L))
    #print(f"the list for number {n} is: {L}")
    return L

   
#ProperDivisor(n)
#https://www.positiveintegers.org/IntegerTables/9901-10000
#rezO =  open(r'C:\Documents\Documents\Documents\___PYTON___\EULER\PythonEuler\P21.txt' ,'w')
i=1
D={}
for i in range(1,10001):
    L=[]
    for j in range(1,i//2+1):
        if(i % j ==0):
            L.append(j)
    D[i]=L
Dsum={}
for k,v in D.items():
    Dsum[k]= sum(v)
    #print("This is list of proper divisors for {0}  is {1}" .format(k,v))
#print(Dsum)
Lamical=[]
for k,v in Dsum.items():
    for k1,v1 in Dsum.items():
        if (v == k1 and  Dsum[v] == k):
            Lamical.append([k,v])
print(Lamical)
        






        