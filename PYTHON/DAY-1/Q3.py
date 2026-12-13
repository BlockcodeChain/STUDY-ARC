# pallindrome number


def PallindromeReverse(num):
     ans=0
     while num > 0:
      lastdigit = num%10
      ans = ans*10 +lastdigit
      num =num//10
     return ans

num=int(input("Enter number: "))

orinum=num
ans = PallindromeReverse(num)
if ans==orinum :
     print(" Yes ",orinum ," is Pallindrome ")
else:
     print(" No ",orinum ," is not a  Pallindrome ") 