class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        l=[]
        for i in accounts:
            c=0
            for j in i:
                c+=j
            l.append(c)
        return max(l)
        