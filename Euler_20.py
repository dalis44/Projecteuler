
global pr 
pr = '1'

global pr1
global pr2

def Suma(S1,S2):
    S1= S1[::-1]
    S2= S2[::-1]
    Ad =[]
    global pr
    rest =0
    k=0
    for j in range(len(S1)):
            k+=1
            rez =  (ord(S1[j])- 48) + (ord(S2[j])- 48) + rest
            if(rez>9 and k!= len(S1) and len(S1)!=1):
                    aux = rez%10
                    rest = rez//10
                    Ad.append(aux)
            elif(rez>9 and k== len(S1) and len(S1)!=1): # this is for last product , entire 2 digit number will be considered
                Ad.append(rez)
            else:
                Ad.append(rez)
                rest=0
    Ad.reverse()
    pr = ''.join(str(e) for e in Ad)
    print(pr)
    print(Ad)



def produs(i):
        aux1=0
        aux=0
    #for i in range(2,10): 
        global pr1
        pr1 = pr
        Si = pr1[::-1] # reverse order for product operation
        k=0
        Ll=[]
        aux1 =0
        for j in range(len(Si)):
            k+=1
            rez = (ord(Si[j])- 48) *i + aux1
            if(rez>9 and k!= len(Si) and len(Si)!=1):
                    aux = rez%10
                    aux1= rez//10
                    Ll.append(aux)
            elif(rez>9 and k== len(Si) and len(Si)!=1): # this is for last product , entire 2 digit number will be considered
                Ll.append(rez)
            else:
                Ll.append(rez)
                aux1=0
        Ll.reverse()
        pr1 = ''.join(str(e) for e in Ll)
        #pr = pr1
        return (pr1)
        #print(pr)

stt0 = ''
stt1= ''
for i in range(2,100):
    Fact_99=[]
    if (len(str(i)) == 1):
        Fact_9 = produs(i)
        print(Fact_9)
        pr=pr1
    elif(len(str(i)) > 1):
        pr_p1 = []
        pr_p2 = ''
        Stri = str(i)[::-1]
        for j1 in range(0,len(Stri)):
            digit_0 = int(Stri[j1])
            Fact_99.append(produs(digit_0))
            pr_p1.append(pr1)
            print(pr_p1[i] for i in pr_p1)
        LenMax= max(len(pr_p1[0]) , len(pr_p1[1]))
        if(len(pr_p1[1]) == len(pr_p1[0])):
            pr_p1[0] = ('0' + (pr_p1[0]))
            pr_p1[1] = ( (pr_p1[1]) + '0')
        if((len(pr_p1[0])) < len(pr_p1[1])):
            len0 = (len(pr_p1[1])) - len(pr_p1[0])
            stt0 = (len0 +1)* '0'  
            pr_p1[0] = (stt0 + (pr_p1[0]))
            pr_p1[1] = ((pr_p1[1]) + '0')  
        if((len(pr_p1[0])) > len(pr_p1[1])):
            len1 = (len(pr_p1[0])) - len(pr_p1[1])
            pr_p1[1] = ((pr_p1[1]) + '0') 


        stt0=''
        stt1=''
        Adun = Suma(pr_p1[0] , pr_p1[1])
        #pr= pr1+pr2
        print('=========')
        

pr= pr+ '00'   
print(pr)
P20_Answer =0

for i in pr:
    P20_Answer = P20_Answer + (ord(i)- 48)
print("Factorial Digit Sum = %d" % P20_Answer)
