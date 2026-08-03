class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
            n = len(nums)
            right_prod =1
            left_prd =1
            res =[1]*n

            for i in range(n):
                res[i] = left_prd
                left_prd = left_prd * nums[i]
            
            for i in range(n-1,-1,-1):
                res[i] = res[i] * right_prod
                right_prod = right_prod * nums[i]
            
            return res


