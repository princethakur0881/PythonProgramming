a,b,c=map(int,input().split())
if(a>b and a>c):
    print("a is greater than b,c")
elif(b>c):
    print("b is greater than c,a")
else:
    print("c is greater than a,b")