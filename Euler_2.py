# -*- coding: utf-8 -*-
"""
Created on Fri Sep 13 10:30:47 2019

@author: GFQ7OI7
"""
L=[]
def fibo(n):
   
    if (n<2):
        return n
    else: 
        #
        return (fibo(n-2) + fibo(n-1))

       
print("%d=====" %fibo(5))
n=4000002
s=0
for i in range(n):
    L.append(fibo(i))
    if(L[i]%2==0):
      s=s+L[i]
    print("fiboTerm--%d = %d" % (i,L[i])) 
#for i in range((len(L))):
#print(L[:])
  
  
#---------------Second solution 
suma =0 
first =1
second =2
fibo=0

i=0
while (i< 100):
    i=i+1
    fibo = first + second
    first =second
    second = fibo
    if (fibo > 4*pow(10,6)):
         break
    elif (fibo%2 == 0):
        suma=suma+fibo

    
    
