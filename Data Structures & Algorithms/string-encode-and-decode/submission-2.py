class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            result += str(len(s)) + '#' + s
        return result

    def decode(self, s: str) -> List[str]:
        arr = []
        i = 0
        print(s)
        while i < len(s):
            # `j` starts 1 char to the right of `i`
            j = i + 1
            while s[j] != '#':
                # searching for the 1st $
                j += 1
            length = int(s[i: j])
            arr.append(s[j + 1: j + length + 1])
            i = j + length + 1

        return arr
