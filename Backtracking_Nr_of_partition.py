#n=4
s=[0]*20
def printSolution(k):
    for i in range(1,k):
        print(s[i])
    print('==========')


def part(lev,n):
    s[lev]=n
    printSolution(lev) 

    for i in range(1,(s[lev]-1)):
        s[lev]=s[lev] - i
        part(lev+1,i)
        s[lev]=s[lev] + i

part(1,4)