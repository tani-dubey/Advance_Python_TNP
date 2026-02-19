class Solution:
    def findDuplicates(self, nums):
        seen= set();i=0;ret=[]

        while i<len(nums):
            if nums[i] in seen:
                ret.append(nums[i])
            seen.add(nums[i])
            i+=1
        return ret
    
obj=Solution()
print(obj.findDuplicates([4,3,2,7,8,2,3,1]))