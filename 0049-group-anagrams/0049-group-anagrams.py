class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # need to turn the frequencies into a tuple of size 26 and use that to group them together
        freq = defaultdict(list)
        for string in strs:
            vals = [0] * 26
            for c in string:
                idx = ord(c) - ord('a')
                vals[idx] += 1
            t = tuple(vals)
            freq[t].append(string)
        
        return list(freq.values())