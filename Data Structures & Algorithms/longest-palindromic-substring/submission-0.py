class Solution:
    def longestPalindrome(self, s: str) -> str:
        final = ''
        def check(i,j):
            while i >= 0 and j < len(s) and s[i] == s[j]:
                    i -= 1
                    j += 1
            return i + 1, j
        
        for i in range(len(s)):
            l1, r1 = check(i, i)
            l2, r2 = check(i, i+1)
            if r1 - l1 > len(final):
                final = s[l1:r1]
            if r2 - l2 > len(final):
                final = s[l2:r2]
        return final