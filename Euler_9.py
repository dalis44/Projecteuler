import os
os.system('clear')

for i in range (0,1000):
  for j in range(i,1000):
    for c in range(j,1000):
      if((i<j and j< (c) and (i+j+c == 1000)) and (pow(c,2) == pow(i,2) + pow(j,2))):
          print(i)
          print(j)
          print(c)
  