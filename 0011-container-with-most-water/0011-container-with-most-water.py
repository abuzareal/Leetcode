class Solution:
    def maxArea(self, nums: list[int]) -> int:
        i, j = 0, len(nums) - 1
        res = 0
        while i < j:
            height = min(nums[i], nums[j])
            width = j - i
            area = height * width
            res = max(area, res)
            
            if nums[i] < nums[j]:
                i += 1
            else:
                j -= 1
        return res