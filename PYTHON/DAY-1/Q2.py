# reverse a number 

def ReverseNum(orinum):
     ans=0
     while orinum > 0:
       lastdigit=orinum%10
       ans=ans *10 +lastdigit
       orinum=orinum//10     
     return ans     

# original number
orinum=int(input("Enter Number"))

revnum=ReverseNum(orinum)

print("Reverse Number: ",revnum)

# tc ->o(n)
# sc ->o(1)