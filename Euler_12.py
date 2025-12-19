
#Euler 12
#NrOfDivisors =0
#TriangleNr=500 #no sense to start from 0 since nr o divisors must be over 500
#while(NrOfDivisors<500):
    #NrOfDivisors=0
   # TriangleNr = TriangleNr + (TriangleNr + 1)
   # for i in range(1,TriangleNr//2):
    #    if (TriangleNr % i ==0):
      #      NrOfDivisors = NrOfDivisors + 1
#else:
   # print(TriangleNr) 


def IsDivisor(prii):
    D={}
    p=0
    i=2
    while(i<=prii):
        while(prii % i ==0):
            p+=1
            prii=prii/i
            D[i]=p
        i=i+1
        p=0    
    return D


gata =0
n=0
k=1
D1={}
while(gata == 0):
    n=n+k
    k=k+1
    D1=IsDivisor(n)
    vall=1
    for key, value in D1.items():
        vall *= (value+1)
    if((vall +2) >500):# +2 inseamna ca se imparte la 1 si la el insusi
        print(n)
        gata=1






