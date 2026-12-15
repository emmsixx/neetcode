class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        pre = [0] * len(nums)
        suf = [0] * len(nums)
        res = [0] * len(nums)

        for i in range(len(nums)):
            pre[i] = prod
            prod *= nums[i]

        prod = 1

        for i in range(len(nums)-1, -1, -1):
            suf[i] = prod
            prod *= nums[i]

        for i in range(len(nums)):
            res[i] = pre[i] * suf[i]

        return res
