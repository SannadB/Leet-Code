class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsDict = {}
        for i, num in enumerate(nums):
            numsDict[num] = i
        for i, num in enumerate(nums):
            compliment = target - num
            if compliment in numsDict and numsDict[compliment] != i:
                return [i, numsDict[compliment]]
        return []