class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq_map={}
        n=len(nums)
        for num in nums:
            freq_map[num]=freq_map.get(num,0)+1
        
        for key,value in freq_map.items():
            if value>(n//2):
                return key
        
        return -1
