r=input("Enter a string: ")
es=""
i=0
while i < len(r):
    d=1
    for j in r[i+1::]:
        if r[i]!=j:
            break
        d=d+1
    es=es+r[i]+str(d)
    i=i+d

print(es)
