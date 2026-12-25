class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # Var: necessary hash
        need_hash = {}
        window_hash = {}
        
        # Var: Left / right
        res_left = 0
        res_len = 0  

        # Var: else
        check = 0     
        left = 0 

        # Cập nhật giá trị vào hash
        for ch in t:
            if ch not in need_hash:
                need_hash[ch] = 0
                window_hash[ch] = 0
            need_hash[ch] += 1
        
        for right in range(len(s)):
            if s[right] in need_hash:
                window_hash[s[right]] += 1

                if window_hash[s[right]] == need_hash[s[right]]:
                    check += 1
                
                while check == len(need_hash):
                    window_len = right - left + 1
                    
                    if res_len == 0 or window_len < res_len:
                        res_left = left
                        res_len = right - left + 1

                    if s[left] in window_hash:
                        window_hash[s[left]] -= 1

                        if window_hash[s[left]] < need_hash[s[left]]:
                            check -= 1
                    
                    left += 1
        
        return s[res_left:res_left + res_len]
                    


