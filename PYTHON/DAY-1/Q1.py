# count digits


# funtion
def CountNumber(num):
     num = abs(num)

     if num == 0:
        return 1
     count=0

     while num > 0:
       lastdigit=num%10
       num=num // 10
       count =count+1
     
     return count

num =int(input("Please Enter Number:"))

ans=CountNumber(num)
print("Digits in ",num, " = ",ans)
