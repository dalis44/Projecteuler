def prim(nr):
    for i in range(2,nr//2+1):
        if(nr%i == 0):
            return 0
    return 1



n= 600851475143

i=2  
while(i< 13195):
    while(n%i ==0 and prim(i)):
        n=n/i
        print('i=%d'%i)
    i=i+1

    


#for i in range(2, n//2):
    #if(n%i==0 and prim(i)!=0):
        #print(i)
        