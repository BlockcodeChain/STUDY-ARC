# armstrong number
def Countdigit(num):
     count=0
     while num > 0:
          lastdigit=num%10
          num=num//10
          count=count+1 
     return count 

#   multiply
def armstrong(orinum,nod):
     total=0
     while orinum > 0 :
      lastdigit=orinum%10
      total=total+lastdigit ** nod
      orinum=orinum//10
     return total
num=int(input("Enter Number:"))
# count digit

nod=Countdigit(num)

orinum=num

checkarmstrong=armstrong(orinum,nod)

if orinum==checkarmstrong:
     print(orinum ,"  is armstrong number")
else:
     print(orinum ,"  is not armstrong number")