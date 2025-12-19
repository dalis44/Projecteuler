SU_NUMBERS =0
Months={}
Months['Jan']= 31
Months['Feb']= 28
Months['Mar']=31
Months['Apr']= 30
Months['May']= 31
Months['Jun']=30
Months['Jul']= 31
Months['Aug']= 31
Months['Sep']=30
Months['Oct']= 31
Months['Nov']= 30
Months['Dec']=31
week={}
week={1:'Mo', 2:'Tu',3:'We', 4:'Th', 5:'Fr', 6:'Sa',7:'Su'}
def YEAR_NrOfDays():
    first = 1901
    last = 2000
    k29=0
    k28=0
    LeapYear={}
    for i in range(1900,2000+1):
        if (i%4 == 0 and i%400 !=0 and i%100 !=0):
            LeapYear[i]=29
        elif(i%4 == 0 and i%400 ==0 and i%100 ==0):
            LeapYear[i]=29
        elif(i%4 != 0 and i%400 !=0 and i%100 ==0):
            LeapYear[i]=29
        else:
            LeapYear[i]=28
    for k,v in LeapYear.items():
        if (v == 29):
            #print('Leaps year is %d'%k)
            k29+=1
        else:
            k28+=1
            #print('Not leaps year is %d'%k)
    print('Nr of leaps year is %d'% k29)
    print('Nr of NOT leaps year is %d'% k28)

def YEAR_NrOfDaysFeb(i):
    first = 1901
    last = 2000
    k29=0
    k28=0
    LeapYear={}
    if (i%4 == 0 and i%400 !=0 and i%100 !=0):
            return 29
    elif(i%4 == 0 and i%400 ==0 and i%100 ==0):
            return 29
    elif(i%4 != 0 and i%400 !=0 and i%100 ==0):
            return 29
    else:
            return 28


#for i in (range(1900,2000)):
#for k,v in Months.items():
def gainDays(day):
    for k,v in week.items():
        if(v == day):
            return k
#===========================================================================            
FirstWeekDay = week[1] # it is Monday
for i in range(1900,2000+1):
    if(YEAR_NrOfDaysFeb(i) == 29):
        Months['Feb']= 29
    else:
        Months['Feb']= 28

#by deviding by 7 will get the same day as first day o the month , then + with the rest days and we will have the next month First day
    for k,v in Months.items():
        restDays = (Months[k]) % 7 
        GainnD = gainDays(FirstWeekDay)
        check = restDays + GainnD
        if (check>7):
            check = check -7 
        FirstWeekDay = week[check]
        if (FirstWeekDay == 'Su' and i != 1900):
            SU_NUMBERS += 1

    
print("Numner of Sundays as 1st day of Month is %d "%  SU_NUMBERS)
YEAR_NrOfDays()