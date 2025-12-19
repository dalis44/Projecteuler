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

FileT = open(r'C:\Documents\Documents\Documents\___PYTON___\EULER\PythonEuler\P18_1.txt','r')
#Triangle = FileT.readline() 
#print(Triangle)
CurrentLine = ''
Gr ={}
def Graf(cuLine, nexLine):
    cuLineSpl =  cuLine.split()
    nexLineSpl = nexLine.split()
    for i in range(0,len(cuLineSpl)):
        if(len(cuLineSpl[i]) > 1):
            parent = (ord(cuLineSpl[i][0])- 48) *10 + (ord(cuLineSpl[i][1])- 48)
            Gr[parent] = [((ord(nexLineSpl[i][0]) -48)*10) + (ord(nexLineSpl[i][1])- 48), (ord(nexLineSpl[i+1][0]) -48)*10  + (ord(nexLineSpl[i+1][1])- 48)]
        elif(len(cuLineSpl[i]) <= 1 and len(nexLineSpl[i]) <=1 and len(nexLineSpl[i+1]) <=1):
            parent = (ord(cuLineSpl[i])- 48)
            Gr[parent] = [((ord(nexLineSpl[i]) -48)) , (ord(nexLineSpl[i+1])- 48)]
CurrentLine = FileT.readline().strip('\n')
while( FileT):
    if ( CurrentLine == ''):
        break
    NextLine = FileT.readline().strip('\n')
    if(NextLine != ''):
        Graf(CurrentLine,NextLine)
        CurrentLine = NextLine
    else:
        break
    FileW = open(r'C:\Documents\Documents\Documents\___PYTON___\EULER\PythonEuler\P18_result.txt','w')
    for k,v in Gr.items():
        FileW.writelines(str(k))
        FileW.writelines('\n')
        FileW.writelines(str(v))
        FileW.writelines('\n')
    FileW.close()
    print(Gr)

 
FileT.close()


