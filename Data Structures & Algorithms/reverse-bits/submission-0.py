class Solution:
    def reverseBits(self, n: int) -> int:
        results = [0] * 32
        number = 0

        for i in range(32):
            if n == 0:
                break
            bit = n % 2
            results[i] = bit
            n = n // 2
        
        for i in range(len(results)):
            number += results[i] * (2 ** (31 - i))
        
        return number