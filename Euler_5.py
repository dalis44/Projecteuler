# 2520 is the smallest number that can be divided by each of the numbers from 1 to 10 without any remainder.
# What is the smallest positive number that is evenly divisible by all of the numbers from 1 to 20?


def euler_5():
    k = 1
    n = 20
    while (k):
        kount = 0
        print(n)
        for i in range(1, 21):
            if (n % i == 0):
                kount += 1
            else:
                continue
        if kount == 20:
            print('Number = ', n)
            k = 0
        else:
            n = n + 20
euler_5()
