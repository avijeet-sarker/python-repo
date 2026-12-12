i=1
while i<=5:
    print("hello")
    i+=1

i=5
while i>=1:
    print("hello")
    i-=1    

nums=[1,2,43,56,13,15,45,67,23,56]    #traverse
idx=0
while idx < len(nums):
    print(nums[idx])
    idx+=1

nums1=[1,2,43,56,13,15,45,67,23,56]
x=56    
idx=0
while idx < len(nums):
    if(nums1[idx]==x):
        print("found")
    else:
        print("founding...")    
    idx+=1    

i=1
while i<=5:
    print(i)
    if(i==3):
        break
    i+=1  

i=0
while i<=5:
    if(i==3):
        i+=1 
        continue
    print(i)
    i+=1 

num=[1,2,43,56,13,15,45,67,23,56]   
for val in num:
    print(val)
else:
    print("end")    
