import array
numbers=array.array('i',[1,2,3,4,5]) 
print(numbers)

# Float Array
import array
floats=array.array('f',[1,1,2,2,3,3,])
print(floats)

#Accesssing elements
import array
nums=array.array('i',[10,20,30,40])
print(nums[0])
print(nums[1])

#slicing array
import array
nums=array.array('i',[10,20,30,40])
print(nums[:2])
print(nums[::-1])

#addding elements
import array
nums=array.array('i',[1,2,3,4])
nums.append(5)
print(nums)