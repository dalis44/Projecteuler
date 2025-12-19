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
    for i in range(n+1):
         stv.append(-1)

def Init(i,stv):   
    stv[i]=-1

def Solutie():# k starts from 0 that's why n-1 is considered, k is index of stv
    global solution_index
    if(k == n): 
        solution_index = solution_index + 1
        return 1
    else: return 0

def printValues(stv):
    print(stv)


n=9
k=0 # k is just index
solution_index = 0
stv=[]
IsA = False
Define()
WriteSolution = open(r'C:\Documents\EULER\PythonEuler\pr24.txt','w')
while(k>=0):
    #IsA = IsAvalue(k,stv)
    while ( IsAvalue(k,stv) and nrIsValid(k,stv)): 
        if (IsA ):
            if(Solutie()):               
                #print(stv)
                if (solution_index == 1000000):
                    WriteSolution.writelines(str(stv))
                    WriteSolution.writelines("\n")
                k=k-1
        #Init(k,stv)
            else:
                k=k+1
                Init(k,stv)
    else:
        if (not IsA ):
            k=k-1
WriteSolution.close()