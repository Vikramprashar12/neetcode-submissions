class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            freqMap = 26*[0]
            for c in s:
                freqMap[ord('a')-ord(c)]+=1
            res[tuple(freqMap)].append(s)
        
        return list(res.values())
                