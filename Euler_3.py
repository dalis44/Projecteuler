# https://gimnasticamentala.blogspot.com/2015/01/factori-primi-definitie-formula.html
def IsPrim(prii):
    for i in (range(2,(prii) +1)):
        if prii % i ==0:
            return 0
    return 1   # if no divisor found only then it is prime 




def LargestPrimefactor():
    p=0
    n= 600851475143
    prii =2
    estePrim =1
    while(n>1):
        while(n%prii==0 and estePrim==1):
            p+=1
            n=n/prii
            print("n= %d"%n)
            print("pri= %d"%prii)
            print("================")
        prii = prii + 1
        estePrim=0
        estePrim=IsPrim(prii)
    else:
        print("Largest prime factor of the number 600851475143  is = %d "%(prii-1))
LargestPrimefactor()
