# count digit method 2

from math import  *

num=int(input("Enter Number:"))

if num == 0:
    ans = 1
else:
  ans=int(log10(num) +1)
print("Digits in ",num,"=",ans)


# tc =0(logn)
# sc=o(1)