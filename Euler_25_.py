def fibo():
    a=0
    b=1
    while(True):
        yield(a)
        a,b= b, a+b
        
for i,v in enumerate(fibo()):
    if(len(str(v))==1000):
        print(i)
        break
