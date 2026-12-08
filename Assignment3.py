#0 1 1 2 3 5 8 13
count=0
a=0
b=1
while count<=10:
    print(a,end=' ')
    c = a + b
    a = b
    b = c
    count+=1
    
