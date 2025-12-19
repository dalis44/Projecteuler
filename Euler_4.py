# A palindromic number reads the same both ways. The largest palindrome made from the product of two 2-digit numbers is 9009 = 91 × 99.
# Find the largest palindrome made from the product of two 3-digit numbers.
import math

#--------------- First variant of: check if palindrom ------------------
def PalindromFct(variabila):
    int(variabila)
    auxvar = 0
    n = variabila
    while (variabila):
        auxvar = (auxvar * 10) + variabila % 10
        variabila = math.floor(variabila / 10)
    if n == auxvar:
        return 1
    else:
        return 0
#-------Main fct---------
def euler_4():
    produs_p = 0
    k=0
    for i in range(100, 1000):
        for j in range(i, 1000):
            #print ('i= %d , j= %d , i*j= %d', i,j,i*j)
            produs_p = i * j
            if PalindromFct(produs_p):
                if(k<produs_p):
                    k=produs_p
            else:
                continue
    print('The largest palindrome made from the product of two 3-digit numbers = ',k)

# ---------------fct Call------------------
euler_4()

