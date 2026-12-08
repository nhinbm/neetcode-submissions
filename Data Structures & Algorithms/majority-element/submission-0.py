class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = {}
        
        for i in range(len(nums)):
            if nums[i] not in freq:
                freq[nums[i]] = 0
            freq[nums[i]] += 1

            if freq[nums[i]] > (len(nums) // 2):
                return nums[i]
        
    
 