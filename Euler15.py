n=3
#global k
st=[]
st=[0]*n
k=0
AS=0
permutari =0
#for i in range(n):
     #st.append(0)
  
def Am_Succesor():
  global AS
  if(st[k]<n):
    st[k]+=1
    AS=1
    return 1
  else:
    AS=0
    return 0

def Init():
  st[k]=0

def Is_Valid():
  for i in range(0,k):
    if(st[i]==st[k]):
      return 0
  return 1

def PrintSol():
  for i in range(n):
    print(st[i])
  print("=========================")

def OneCycleFinished():
  if(k == n-1):
    return 1
  else:
    return 0


def back():
  global permutari
  global k
  Init();
  # k>-1 assure that all cycles will be run,k will decrease untill -1- stop condition
  while (k>-1):
    while((Am_Succesor()) and (not Is_Valid())):
      continue
    if(AS==1):
      if(OneCycleFinished()):
        PrintSol()
        permutari +=1
        #print("Permutarea %d" %permutari )
        #k=k-1
      else:
        k = k+1
        Init()
    else:
      k=k-1    
  print("Permutari = %d" %permutari)
      
back()
aa=[]
aa=[0]*n