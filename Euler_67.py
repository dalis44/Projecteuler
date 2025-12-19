# READ TRIANGLE AS A GRAPH (BINARY TREE)

tr =\
'''
75
95 64
17 47 82
18 35 87 10
20 04 82 47 65
19 01 23 75 03 34
88 02 77 73 07 63 67
99 65 04 28 06 16 70 92
41 41 26 56 83 40 80 70 33
41 48 72 33 47 32 37 16 94 29
53 71 44 65 25 43 91 52 97 51 14
70 11 33 28 77 73 17 78 39 68 17 57
91 71 52 38 17 14 91 43 58 50 27 29 48
63 66 04 68 89 53 67 30 73 16 69 87 40 31
04 62 98 27 23 09 70 98 73 93 38 53 60 04 23'''

FileT = open(r'C:\Documents\Documents\Documents\___PYTON___\EULER\PythonEuler\P67.txt','r')
#Triangle = FileT.readline() 
#print(Triangle)
global CurrentLine 
global nexLine

def StringToInt(line):
    parent =[]
    for i in range(0,len(line)):
        if(len(line[i]) > 1):
            parent.append((ord(line[i][0])- 48) *10 + (ord(line[i][1])- 48))
        elif(len(line[i]) <= 1):
            parent.append(ord(line[i])- 48)
    return parent

def RowCheck(cuLine, nexLine):
    #cuLineSpl =  cuLine.split()
    #nexLineSpl = nexLine.split()
    for i in range(0,len(nexLine)):
        if(i==0):
            nexLine[i]+=cuLine[i]
        elif(i == len(nexLine)-1):
            nexLine[i] += cuLine[i-1]
        else:
            left = nexLine[i] + cuLine[i-1]
            right = nexLine[i] + cuLine[i]
            nexLine[i] = left if (left > right) else right



CurrentLine = FileT.readline().strip('\n')

#RowNumber =0
while( FileT):
    if ( CurrentLine == ''):
        break
    NextLine = FileT.readline().strip('\n')
    if(NextLine != ''):
        #RowNumber +=1
        if(type(CurrentLine)!= list):
             CurrentLine =  CurrentLine.split()
             CurrentLine = StringToInt(CurrentLine)
        NextLine = NextLine.split()
        #parent = (ord(cuLineSpl[i][0])- 48) *10 + (ord(cuLineSpl[i][1])- 48)      
        NextLine = StringToInt(NextLine)
        RowCheck(CurrentLine,NextLine)
        CurrentLine = NextLine
    else:
        break
maxN =0
for i in CurrentLine:
        if (i >maxN):
            maxN = i

print(maxN)
FileW = open(r'C:\Documents\Documents\Documents\___PYTON___\EULER\PythonEuler\P18_result.txt','w')
FileW.close()


FileT.close()


