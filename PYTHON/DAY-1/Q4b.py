# armstrong number method 2

num=int(input("Enter Number: "))
nod=len(str(num))

# multiply with length
orinum=num
total=0
while num > 0:
     lastdigit=num%10
     total=total + lastdigit**nod
     num=num//10

if(total==orinum):
     print(orinum, " is Armstrong Number")
else:
     print(orinum, " is not Armstrong Number")


# TC = O(\log n)
sc=o(1)