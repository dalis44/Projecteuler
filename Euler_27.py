#------by Eugen 
import os
k=0
os.system('clear')
n=100
n=int(n)
WriteList = open(r'C:\Documents\EULER\PythonEuler\PB27.txt','w')
PrimeNrList = n*[True]
for i in range(3,int(n**0.5)+1,2):
  if(PrimeNrList[i]):
    WriteList.writelines(str('\n=========%s  \n'%i))
    PrimeNrList[i*i::i] = [False]* ((n-i*i-1)//(i)+1)
    WriteList.writelines(str(PrimeNrList))
sum=0
for i in range(3,n,2):
  if (PrimeNrList[i]==True):
    sum = sum + i
WriteList.close()
print(k)
print(sum+2)