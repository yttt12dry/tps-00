x=input("Entrez un entier : ")
s=0
r=0
for c in x:
    v=int(c)
    i=1
    for i in range(1, v):
        v=v*i
    r=r+v
if r==int(x):
    print(x,"est un nombre fort")
else:
    print(x,"n'est pas un nombre fort")