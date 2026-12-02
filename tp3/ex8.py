x=input(" entre la chaine de caractere : ")
e=input(" entre le caractere a compter : ")
s=0
for c in x:
    if c==e:
        s=s+1
print(s)