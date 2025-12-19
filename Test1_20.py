pr_p1 = ['479001600' , '1437004800']
LenMax= max(len(pr_p1[0]) , len(pr_p1[1])) +1
LenMax1= abs(len(pr_p1[0])) - abs(len(pr_p1[1]))
len0 = (len(pr_p1[1])) < len(pr_p1[0])

if((len(pr_p1[0])) < len(pr_p1[1])):
            len0 = (len(pr_p1[1])) < len(pr_p1[0])
            #aa0 = LenMax - len(pr_p1[0])
            stt0 = (len0 +1)* '0'  
            pr_p1[0] = (stt0 + (pr_p1[0]))
            pr_p1[1] = ((pr_p1[0]) + '0')
elif((len(pr_p1[1])) < LenMax):
            aa1 = LenMax - len(pr_p1[1])  
            #stt1 = aa1 * '0'
            #stt1 = '0'
            pr_p1[1] = ( (pr_p1[1]) + '0')
if(len(pr_p1[1]) == len(pr_p1[0])):
            pr_p1[0] = ('0' + (pr_p1[0]))
            pr_p1[1] = ( (pr_p1[1]) + '0')
print(pr_p1)