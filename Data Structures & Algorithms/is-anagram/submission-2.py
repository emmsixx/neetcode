class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s) != len(t)):
            return False

        ss = {}

        for x in s:
            if x in ss.keys():
                ss[x] += 1
            else:
                ss[x] = 1

        for x in t:
            if x in ss and ss[x] > 0:
                ss[x] -= 1

            else:
                return False

        return True