class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        head_s = 0
        head_t = 0

        if len(s) == 0: 
            return True
        
        while head_s < len(s) and head_t < len(t):
            if s[head_s] == t[head_t]:
                head_s += 1
            head_t += 1
        
        return head_s == len(s)