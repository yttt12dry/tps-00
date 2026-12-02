q=input("entre la chaine de caractere : ")
r=""
for c in q:
    if c not in r:
        r=r+c
print(r)