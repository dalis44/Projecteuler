# By listing the first six prime numbers: 2, 3, 5, 7, 11, and 13, we can see that the 6th prime is 13.
# What is the 10 001st prime number?


def euler_7():
    gotTheEnd = 1 #because n starts from 3 not from 2 which is prime as well , so => +1 prim nr
    n = 3
    isEven = 0
    print('start')
    while gotTheEnd <10001:
        for i in range(2, n):
            isEven = 0
            if n % i == 0:
                isEven = 1
                break
            else:
                continue
        if(isEven == 0):
                gotTheEnd += 1
                n += 2
        else:
            n+=2

    print('n=',n-2)
    print('gotTheEnd=', gotTheEnd)
euler_7()