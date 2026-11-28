lst =[10,[20,30,40],(50,60,70),{9,10,11},{1:'x',2:'y'}]
print(lst)

lst1=[10,20,30]
lst2=[40,50,60]
lst3=lst1+lst2
print(lst1)
print(lst2)
print(lst3)


lst=[0]*5
print(lst)
lst1=[1,2,3]*3
print(lst1)

profits=[200,450,300]
max_profit=profits[0]
for p in profits:
    if p>max_profit:
        max_profit=p
print("highest profit:",max_profit)


sum=0
for x in [10,20,30]:
    sum=sum+x
print(sum)

mul=1
for x in [10,20,30]:
    mul=mul*x
print(mul)


count=0
for x in [10,20,30]:
    count=count+1
print(count)

nums=[2,5,9,1,9]
n=len(nums)
for i in range(n):
    for j in range(n-1):
        if nums[j]>nums[j+1]:
            nums[j],nums[j+1]=nums[j+1],nums[j]
print(nums)


