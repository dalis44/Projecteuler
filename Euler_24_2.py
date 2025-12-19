#https://blog.dreamshire.com/solutions/project_euler/project-euler-problem-024-solution/

print(1000000 - 362880*2) # 274240 -1 because indexing starts from 0  = 274239 
#2, 1, 3, 4, 5, 6, 7, 8, 9, 10]   strt with
TakeSolution = open(r'C:\Documents\Documents\Documents\___PYTON___\EULER\PythonEuler\p24.txt','r')  
k=0
for i in range(362880*2):
    st = TakeSolution.readline()
    k=k+1
    if(st[0]=='4'):
        print(k)