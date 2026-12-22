class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need_hash = {}
        window_hash = {}
        left = 0
        check = 0
        res = ""

        for ch in t:
            if ch not in need_hash:
                need_hash[ch] = 0
                window_hash[ch] = 0
            need_hash[ch] += 1
        
        for right in range(len(s)):
            if s[right] not in window_hash:
                continue

            char = s[right]
            window_hash[char] += 1

            if window_hash[char] == need_hash[char]:
                check += 1
            
            while check == len(need_hash) and left <= right:
                # Shrink window
                if res == "" or (right - left + 1) < len(res):
                    res = s[left:right+1]
                
                # Remove character from window
                char = s[left]

                if s[left] in window_hash:
                    window_hash[char] -= 1

                    if window_hash[char] < need_hash[char]:
                        check -= 1
                
                # Shrink window
                left += 1
            
        return res


            
        
