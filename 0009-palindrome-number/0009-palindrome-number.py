class Solution:
    def isPalindrome(self, x: int) -> bool:
        a=str(x)
        b="".join(reversed(a))

        return a==b
        