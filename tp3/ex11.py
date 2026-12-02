x=input("enter la chaine de caractere : ")
for c in x:
    v=int(c)
    i=1
    for i in range(1, v+1):
        print("*"*i)