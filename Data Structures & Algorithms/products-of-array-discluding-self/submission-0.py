class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product=1
        c=0
        for num in nums:
            if num != 0:
                product = product*num
            else:
                c += 1

        for i,num in enumerate(nums):
            if c == 1:
                if num == 0:
                    nums[i]=product
                else:
                    nums[i]=0
            elif c >=2:
                nums[i] = 0
            else:
                nums[i] = product // num
        return nums