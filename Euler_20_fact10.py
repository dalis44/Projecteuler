prod =1
for i in range(1,10):
    prod = prod* i
    #print(prod)
    print('Char of %d is %s' % (i , chr(i +48)))

a=11
for i in range(11,21):
    Si = str(i)
    for Sdigit in Si:
        print('this is %s'% Sdigit)

pr = '1'
aux1=0
aux=0
interRez=''
for i in range(2,10):
    Si = pr[::-1] # reverse order for product operation
    k=0
    Ll=[]
    aux1 =0
    for j in range(len(Si)):
        k+=1
        interRez = ''
        rez = (ord(Si[j])- 48) *i + aux1
        if(rez>9 and k!= len(Si) and len(Si)!=1):
                aux = rez%10
                aux1= rez//10
                Ll.append(aux)
        elif(rez>9 and k== len(Si) and len(Si)!=1): # this is for last product , entire 2 digit number will be considered
            Ll.append(rez)
            #Ll.reverse()
        else:
            Ll.append(rez)
            #Ll.reverse()
            aux1=0

        #interRez = interRez + chr(aux +48)
        #interRez = interRez + chr(rez +48)
    Ll.reverse()
    pr = ''.join(str(e) for e in Ll)
print(pr)