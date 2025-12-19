# A palindromic number reads the same both ways. The largest palindrome made from the product of two 2-digit numbers is 9009 = 91 × 99.
# Find the largest palindrome made from the product of two 3-digit numbers.
import math


#---------------Second variant of: palindrom check------------------
def PalindromF(variabila):
    PalCheck: int = int(str(variabila)[::-1])
    if variabila == PalCheck:
        return 1
    else:
        return 0
#-------Main fct---------
def euler_4_1():
    produs_p = 0
    k=0
    for i in range(100, 1000):
        for j in range(i, 1000):
            #print ('i= %d , j= %d , i*j= %d', i,j,i*j)
            produs_p = i * j
            if PalindromF(produs_p):
                if(k<produs_p):
                    k=produs_p
            else:
                continue
    print('The largest palindrome made from the product of two 3-digit numbers = ',k)


# ---------------fct Call------------------
euler_4_1()
