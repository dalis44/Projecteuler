Citeste =  open(r'C:\Documents\Documents\Documents\___PYTON___\EULER\PythonEuler\0022_names.txt' ,'r')
cont = Citeste.read()
Citeste.close()

contL = cont[1:-1:1].split('","')
contL.sort()
Scrie =  open(r'C:\Documents\Documents\Documents\___PYTON___\EULER\PythonEuler\0023____names.txt' ,'w')
#for nume in contL:
#    Scrie.writelines(nume + '\n')
Scrie.close()


answer = 0
for nume in contL:
    sum=0
    for j in range(len(nume)):
        sum+= (ord(nume[j])- 65 + 1)
        #print((ord(nume[j])- 65 + 1))
    answer += ((contL.index(nume))+1) * sum
print(answer)