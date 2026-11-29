class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n=len(nums)
        my_dict={}
        
        for i in range(n):
            rem = target-nums[i]
            if rem in my_dict:
                return [my_dict[rem],i]
                
            else:
                my_dict[nums[i]]=i
        
        


