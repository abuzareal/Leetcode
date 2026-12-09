class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        m = len(nums)
        ans = [0] * 2 * m
        for i, n in enumerate(nums):
            ans[i] = n
            ans[i + m] = n
        return ans