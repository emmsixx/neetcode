class Solution:
    def encode(self, strs: List[str]) -> str:
        enc = ""

        for string in strs:
            output_length = len(string)
            enc += str(output_length) + "|"

            enc += string

        print(enc)

        return enc

    def decode(self, s: str) -> List[str]:

        strs = []
        i = 0

        print("len(s)", len(s))
        while i < len(s):
                print("i", i)
                stop = s.index("|", i)
                print("stop", stop)
                strlen = int(s[i:stop])
                print("strlen", strlen)
                strs += [s[stop+1: stop+1+ strlen]]
                i = stop + 1+strlen
                print("i", i)

        print(strs)
        return strs
