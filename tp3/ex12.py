x=input(" entre la chaine de caractere : ")
r=1
s=0
for c in x:
    v=int(c)
    i=1
    for i in range(2, v+1):
        r=i%2
        if r==0:
           s=s+1
print(s)        