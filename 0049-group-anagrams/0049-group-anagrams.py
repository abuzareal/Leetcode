class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        sorted_map = defaultdict(list)
        for s in strs:
            sorted_str = "".join(sorted(s))
            sorted_map[sorted_str].append(s)

        return list(sorted_map.values())