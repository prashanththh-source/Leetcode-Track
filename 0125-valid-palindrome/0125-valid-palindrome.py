class Solution:
    def isPalindrome(self, s: str) -> bool:
        l=[]
        for i in s.lower():
            if i.isalnum():
                l.append(i)
        
        if l==l[::-1]:
            return True
        else:
            return False
        