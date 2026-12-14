class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen={}
        for i,val in enumerate(nums):
            diff=target-val
            if diff in seen:
                return [seen[diff],i] 
            seen[val]=i
               
        