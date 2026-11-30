class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # need to turn the frequencies into a tuple of size 26 and use that to group them together
        freq = defaultdict(list)
        a = ord('a')
        for string in strs:
            vals = [0] * 26
            for c in string:
                vals[ord(c) - a] += 1
            freq[tuple(vals)].append(string)
        
        return list(freq.values())