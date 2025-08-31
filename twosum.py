class Solution:
    def twoSum(nums: list[int], target: int):
        sum=0
        for i in nums:
            sum=nums[i]+nums(len(nums-(i+1)))
            if (sum==target):
                return [nums[i],nums[len(nums-(i+1))]] 
            else:
                continue
print(twoSum(nums=[1,2,3],target=5))
