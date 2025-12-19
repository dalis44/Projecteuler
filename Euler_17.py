from argparse import HelpFormatter


num_to_alpha =\
        {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten',
            11: 'eleven', 12: 'twelve', 13: 'thirteen', 14: 'fourteen', 15: 'fifteen', 16: 'sixteen', 17: 'seventeen',
            18: 'eighteen', 19: 'nineteen', 20: 'twenty', 30: 'thirty', 40: 'forty', 50: 'fifty', 60: 'sixty',
            70: 'seventy', 80: 'eighty', 90: 'ninety', 100: 'onehundred', 1000: 'onethousand'}

def NLC(n):
    if (n>0 and n <= 20):
         return num_to_alpha[n]
    elif (n > 20 and n <= 100):
      if (num_to_alpha.get(n, 'none') != 'none'):
        return num_to_alpha[n]
      else:
        return (f'{num_to_alpha[n//10 *10]}{num_to_alpha[n %10]}')
    elif (n>100 and n<= 1000 and n%100 !=0):
        if (num_to_alpha.get(n, 'none') != 'none'):
            return num_to_alpha[n]
        else:
            hPart = num_to_alpha[n//100]
            tPart = n%100
            if (num_to_alpha.get(tPart, 'none') != 'none'):
                tPart1 =  num_to_alpha[tPart]
            else:
                nr = tPart % 10
                tPart1 =  (f'{num_to_alpha[tPart//10 *10]}{num_to_alpha[tPart %10]}')    

        return (f'{hPart} hundred and {tPart1}')
    elif (n>100 and n< 999 and n%100 ==0):
          return (f'{(num_to_alpha[n//100])}hundred')  
    elif(n== 1000):
        return (f'{(num_to_alpha[1000])}')  
         


List =[]
for i in range(1,1001):
  rez = NLC(i)
  List.append(rez)

SumOfChar = 0
sum =0
#Ascii code of SPACE is 32, so chr(32) will be conted and disconsidered
for i in List:
    SumOfChar += len(i) - i.count(chr(32))

print(f'Solution for Prb17 = {SumOfChar}')
