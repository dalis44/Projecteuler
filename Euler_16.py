# Sum of 2 numbers

Nr1 = '9999999999'
Nr2 = '9999999999'

#for i in range(1,len(Nr1)+1):
    #print(Nr1[-i])    

sum = ''
aux = 0
for i in range(1,len(Nr1)):
    #print((ord(Nr1[i])) )
    s = (ord(Nr1[-i])-48) + (ord(Nr2[-i])-48) + aux 
    if (s>= 10 and (abs(i) != len(Nr1))):
        aux = s // 10 
        sum = sum + str((s%10))
    elif(s<10 )   :
        sum = sum + str(s)
        aux = s // 10

sum = sum + str((ord(Nr1[0])-48) + (ord(Nr2[0])-48) + aux )[::-1]
Suma = sum[::-1]
print('SUM= %s'% Suma)

#==Euler platform Pb16 Sum of array digits==========================================================================================
def PB16( nr,k):
    if(k==1000):
        return nr
    Nr1 = str(nr)
    Nr2 = str(nr)

#for i in range(1,len(Nr1)+1):
    #print(Nr1[-i])    

    sum = ''
    aux = 0
    for i in range(1,len(Nr1)):
    #print((ord(Nr1[i])) )
        s = (ord(Nr1[-i])-48) + (ord(Nr2[-i])-48) + aux 
        if (s>= 10 and (abs(i) != len(Nr1))):
            aux = s // 10 
            sum = sum + str((s%10))
        elif(s<10 )   :
           sum = sum + str(s)
           aux = s // 10

    sum = sum + str((ord(Nr1[0])-48) + (ord(Nr2[0])-48) + aux )[::-1]
    Suma = sum[::-1]
    return PB16(Suma,k+1)

Putere = ''
Putere = (PB16(2,1))

suma1 = 0
for i in range(0,(len(Putere))):
    suma1 = suma1 + (ord(Putere[i])-48)
print("Pb 16 answer = %d" % suma1)
