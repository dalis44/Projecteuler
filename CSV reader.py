import csv
SPE_file = list(csv.DictReader(open(r'C:\Work\SWC_DRE\01_PROD\40_T\T_DRE_AgyCorr\40_T\30_DYN\10_TI\01_TC\DRE_AgyCorr.csv' ,"r")))
NameList = []
for signal in SPE_file:
     NameList.append((signal["name"]))

print(NameList)

SumOfChar = 0
sum =0
s= 'two hundred and seventynine'
kk = s.count(chr(32))
SumOfChar += len(s)- kk
print(SumOfChar)



from math import factorial

digits = range(10)
res = []
n = 999999 # PE uses 1-based indexing

for i in range(len(digits) - 1, -1, -1):
    index, n = divmod(n, factorial(i))
    res.append(digits.pop(index))

print (''.join(str(i) for i in res))
