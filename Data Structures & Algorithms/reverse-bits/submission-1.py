class Solution:
    def reverseBits(self, n: int) -> int:
        number = 0

        for i in range(32):
            if n == 0:
                break
            bit = n % 2
            n = n // 2
            number += bit * (2 ** (31 - i))
        
        return number