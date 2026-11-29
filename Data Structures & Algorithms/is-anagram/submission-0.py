class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_map1,freq_map2={},{}
        if len(s)!=len(t):
            return False
        for char in s:
            freq_map1[char]=freq_map1.get(char,0)+1
        
        for c in t:
            freq_map2[c]=freq_map2.get(c,0)+1

        return freq_map1==freq_map2