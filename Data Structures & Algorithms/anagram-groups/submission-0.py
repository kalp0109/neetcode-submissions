class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count ={}
        for ch in strs:
            key = "".join(sorted(ch))

            if key not in count:
                count[key] = []
            count[key].append(ch)
        return list(count.values())
