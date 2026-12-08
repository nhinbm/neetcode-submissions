class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        count = 0

        while 2**count < n:
            count += 1
        
        return 2**count == n