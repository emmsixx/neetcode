class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}

        for string in strs:
            freq = [0] * 26

            for c in string:
                freq[ord(c)-ord('a')] += 1
            
            freq = tuple(freq)

            if freq in anagrams:
                anagrams[freq].append(string)
            else:
                anagrams[freq] = [string]
            
        return list(anagrams.values())