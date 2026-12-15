class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        l = 0
        m = l+1
        r = len(nums) - 1
        res = set()

        while l < r:

            nl = nums[l]
            nr = nums[r]
            
            if m >= r:
                l += 1
                while l<r and nums[l] == nums[l-1]:
                    l+=1
                m = l+1
                r = len(nums)-1
            else:
                nm = nums[m]
                if nl+nm+nr < 0:
                    m += 1
                elif nl+nm+nr == 0:
                    res.add((nl,nm,nr))
                    m += 1
                else:
                    r -= 1
            

        return list(res)
