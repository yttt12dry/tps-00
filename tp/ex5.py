n=input("Enter a number: ")
x=0
r=len(n)
for c in n:
    x=x+int(c)**r
if x==int(n):
    print("The number is an Armstrong number.")
else:
    print("The number is not an Armstrong number.") 