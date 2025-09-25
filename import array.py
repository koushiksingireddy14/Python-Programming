import array

numbers=array.array('i',[1,2,3,4,5])
print(numbers)

floats=array.array('f',[1,1,2,2,3,3])
print(floats)

nums=array.array('i',[10,20,30,40])
print(nums[0])
print(nums[-1])

nums=array.array('i',[10,20,30,40])
print(nums[1:4])
print(nums[::-1])

nums=array.array('i',[1,2,3])
nums.append(4)
print(nums)

nums=array.array('i',[1,2,3,4,5])
nums.insert(1,10)
print(nums)

del nums[0]
print(nums)

import array
numbers=array.array('i',[1,2,3,4,5,6,7,8,9,10])
print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))