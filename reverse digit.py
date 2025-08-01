num = 1234
res =0
while num !=0:
    id=num%10
    res=res*10+id
    num=num//10
print(res)
