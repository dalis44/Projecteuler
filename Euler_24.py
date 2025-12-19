#def backT_permutation():

def IsAvalue(k,stv):
    global IsA
    if(stv[k] < n):
        stv[k] +=1
        IsA = True
        return 1
    else :
        IsA = False
        return 0

#def stvackFree(k,stv):
#    if(k < n):
#        return 1
#    else:
#        return 0

def nrIsValid(k,stv):
    #for i in range(0,k+1):
    i=0
    while(i<k):
        if(stv[k] == stv[i]):
            return 0
        i=i+1
    return 1

def Define():   
    global stv 
    for i in range(n):
         stv.append(0)

def Init(i,stv):   
    stv[i]=0

def Solutie():# k starts from 0 that's why n-1 is considered, k is index of stv
    if(k == n-1): return 1
    else: return 0

def printValues(stv):
    print(stv)


n=4
k=0 # k is just index
stv=[]
IsA = False
Define()
while(k>=0):
    #IsA = IsAvalue(k,stv)
    while ( IsAvalue(k,stv) and nrIsValid(k,stv)): 
        if (IsA ):
            if(Solutie()):
                print(stv)
                k=k-1
        #Init(k,stv)
            else:
                k=k+1
                Init(k,stv)
    else:
        if (not IsA ):
            k=k-1
        