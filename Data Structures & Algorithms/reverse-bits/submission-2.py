class Solution:
    def reverseBits(self, n: int) -> int:
        number = 0

        for i in range(32):
            if n == 0:
                break
            bit = n & 1
            n = n >> 1
            number += bit * (1 << (31 - i))

        return number
            