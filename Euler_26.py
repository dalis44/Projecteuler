#for i in range(2,999):
max=0
Intg=0

for i in range(2,1000):
    Lr=[]
    Lm=[]
    rez,mod = divmod(10,i)
    while(True):        
        if(mod not in Lm and mod!=0):
            mod = mod*10
        else:
            break 
        Lr.append(rez)
        Lm.append(mod/10)
        rez,mod = divmod(mod,i)
        if(mod in Lm):
            break  
    if(len(Lr)>max):
        max=len(Lr)
        Intg = i
    if(i==7):
        print("For i =7 we got %")
        print(Lr)
print(max)
print("decimal = %d"%Intg)

