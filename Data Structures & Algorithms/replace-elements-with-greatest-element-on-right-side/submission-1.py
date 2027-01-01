class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        length = len(arr)
        res = [0] * length
        res[length - 1] = -1

        for i in range(1, length):
            res[length - i - 1] = max(res[length - i], arr[length - i])
        
        return res

