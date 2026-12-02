ch=input("Enter a string: ")
rs=input("entre la petite chaine: ")
es=""
i=0
for c in rs:
    for j in ch:
        if c!=j:
            break
        else:
            print("la petite chaine est contenue dans la grande chaine")