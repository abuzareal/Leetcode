class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        for n in nums:
            if n in freq:
                freq[n] += 1
            else:
                freq[n] = 1

        sorted_freq = sorted(freq, key=freq.get, reverse=True)
        return sorted_freq[:k]