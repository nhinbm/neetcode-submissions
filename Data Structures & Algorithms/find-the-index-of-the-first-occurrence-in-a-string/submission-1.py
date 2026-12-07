class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        m = len(haystack)
        n = len(needle)

        for i in range(m - n + 1):
            flag = True

            for j in range(n):
                if haystack[i + j] != needle[j]:
                    flag = False
                    break

            if flag:
                return i
        
        return -1