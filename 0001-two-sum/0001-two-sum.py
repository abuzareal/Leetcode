class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        res = {}
        n = len(nums)
        for i, n in enumerate(nums):
            diff = target - n
            if diff in res:
                return[res[diff], i]
            res[n] = i
        return []
        