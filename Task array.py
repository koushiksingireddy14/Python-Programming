#1
import array
nums=array.array('i',[1,2,3,4,5,6])
print(nums[0])
print(nums[-1])
#4
nums=array.array('i',[1,2,3,4,5,6])
print(nums[::2])

#5
nums=array.array('i',[5,10,15,20,25,30])
slice_nums=nums[:4]

total=0
for num in slice_nums:
    total+=num
print('slice array',slice_nums)
print('sum',total)


#6
nums=array.array('i',[1,2,3,4,5,6])
print(nums[::-1])

#3
nums=array.array('i',[1,2,3,4,5])
print(nums[-3:-1])

#2
nums=array.array('i',[1,2,3,4,5,6,7])
print(nums[2:5])  

#addding 2 arrays
a=array.array('i',[1,2,3])
b=array.array('i',[4,5,6])
result=array.array('i',[a[i]+b[i] for i in range(len(a))])
print(result)