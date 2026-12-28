#Remove duplicates in sorted array in place
nums = [0,1,1,2,3,3,4,4,5]

class Solution:
    def removeDuplicates(self, nums):
        if len(nums) == 0:
            return 0
        i = 0
        for j in range(1, len(nums)):
            if nums[i] != nums[j]:
                i+= 1
                nums[i] = nums[j]
        return i + 1


obj = Solution()

k = obj.removeDuplicates(nums)

print("Total unique elements:", k)
print("Unique array:", nums[:k])

