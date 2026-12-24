class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            s = s.replace('*','**')
            s = s.replace('#','*#')
            res += "#"
            res += s
            res += "##"
        print(res)
        return res
    def decode(self, s: str) -> List[str]:
        res = []    
        st = 0
        curr = ""
        skip = False
        start = True
        for i in range(1,len(s) - 1):
            if skip:
                skip = False
                continue
            if s[i] == '*':
                curr += s[i+1]
                skip = True
            elif s[i:i+2] == '##' and start:
                res.append(curr)
                curr = ""
                skip = True
                start = False
            elif s[i] == '#':
                st = i+1
                start = True
            else:
                curr += s[i]
        return res

                

