class Solution:
    def secondHighest(self, s: str) -> int:
        l=[]
        for i in s:
            if i.isdigit():
                l.append(i)
        b=list(set(l))
        b.sort()
        if (len(b) >= 2):
            return int(b[-2])
        return (-1)
        