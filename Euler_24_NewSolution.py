def fact(n):
    if(n==0): return 1
    return (n * fact(n-1))
#print(fact(9))

nr="0123456789"
#nr1="0123"
Lsol=[]
indx = 1000000 -1
def solutionPb24(nr, indx):
        global Lsol
        if(len(nr)==1):
            Lsol.append(nr)
            return nr
        n,rest = divmod(indx,fact(len(nr)-1))
        Lsol.append(nr[n])
        solutionPb24(nr[:n] + nr[n+1:], rest)
        print (Lsol)
        return Lsol
print(solutionPb24(nr, indx))
#print(solutionPb24(nr, indx))



