number= 0
chainLehgth =0
kount=0
maxN=1000000
for nr in range(13,1000000):
    n=nr
    kount=0  
    while(n>1):
        if(n%2==0):
            n=n/2
            kount+=1
        else:
            n=(3*n)+1
            kount+=1
    if(kount >chainLehgth):
        chainLehgth = kount
        number=nr
print("max number= %d" % number)
print(number)
    



