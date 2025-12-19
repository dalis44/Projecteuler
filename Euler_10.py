#------by Eugen 
import os
os.system('clear')
n=2000000
n=int(n)
PrimeNrList = n*[True]
for i in range(3,int(n**0.5)+1,2):
  if(PrimeNrList[i]):
    PrimeNrList[i*i::i] = [False]* ((n-i*i-1)//(i)+1)
sum=0
for i in range(3,n,2):
  if (PrimeNrList[i]==True):
    sum = sum + i
print(sum+2)

    
#---from  https://stackoverflow.com/questions/2068372/fastest-way-to-list-all-primes-below-n

def primes(n):
    """ Returns  a list of primes < n """
    sieve = [True] * n
    for i in range(3,int(n**0.5)+1,2):
        if sieve[i]:
            sieve[i*i::2*i]=[False]*((n-i*i-1)//(2*i)+1)
    return [2] + [i for i in range(3,n,2) if sieve[i]]