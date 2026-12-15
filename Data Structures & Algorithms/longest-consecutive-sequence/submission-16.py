class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        res = 0
        curr = 1
        for num in nums:
            if num-1 not in nums:
                curr = 1
                i = 1
                while num+i in nums:
                    curr += 1
                    i += 1
    
            res = max(res, curr)
                


        return res