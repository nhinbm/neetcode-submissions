class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_arr = [0] * 26
        t_arr = [0] * 26

        for ch in s:
            code = ord(ch)
            s_arr[code - 97] += 1
        
        for ch in t:
            code = ord(ch)
            t_arr[code - 97] += 1
        
        for i in range(26):
            if s_arr[i] != t_arr[i]:
                return False
        
        return True