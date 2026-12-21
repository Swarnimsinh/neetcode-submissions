class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if(len(nums)<2):
            return False
        nums.sort()
        d = nums[0]
        i = 1
        while(i<len(nums)):
            if(nums[i]==d):
                return True
            d=nums[i]
            i+=1
        return False