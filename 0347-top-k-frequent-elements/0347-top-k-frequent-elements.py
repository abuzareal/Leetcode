class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        res = []
        for num in nums:
            if num in freq:
                freq[num] += 1

            else:
                freq[num] = 1

        sorted_freq = sorted(freq, key=freq.get, reverse=True)
        return sorted_freq[:k]