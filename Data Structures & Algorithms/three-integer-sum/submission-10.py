# Điều kiện: 
# + Số duyệt phải là số âm 
# + Mảng được sắp xếp
# + Khi duyệt 2 số kia, có thể dùng thuật toán two pointers trên mảng đã sắp xếp
# --> dừng lại khi left === right
# --> nếu 2 số cộng nhau < expect : chuyển pointer trái
# --> nếu 2 số cộng nhau > expect : chuyển pointer phải 
# --> Tránh trùng: chỉ move khi nó khác với số trước nó
# [-1, 0, 1, 2, -1, 4]
# [-1, -1, 0, 1, 2, 4]
# cur      L  R
# [-1, -1, 2], [-1, 0, 1]
# Trùng [-1, -1, 0, 2, 2, 4]

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sortedNums = sorted(nums)
        length = len(sortedNums)
        results = []

        for i in range(length):
            if sortedNums[i] > 0:
                break

            if i > 0 and sortedNums[i] == sortedNums[i - 1]: 
                continue

            left = i + 1
            right = length - 1

            while left < right:
                diff = sortedNums[left] + sortedNums[right]

                if diff < -sortedNums[i]:
                    left += 1
                elif diff > -sortedNums[i]:
                    right -= 1
                else:
                    results.append([sortedNums[i], sortedNums[left], sortedNums[right]])

                    while left < right and sortedNums[left + 1] == sortedNums[left]:
                        left += 1

                    while left < right and sortedNums[right - 1] == sortedNums[right]:
                        right -= 1
                    
                    left += 1
                    right -= 1

        return results

        