class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        place = n-1
        l = 0
        r =place
        while (l<=r):
            if (abs(nums[l])>abs(nums[r])):
                res[place] = nums[l]*nums[l]
                l = l+1
            else: 
                res[place] = nums[r]*nums[r]
                r=r-1
            place= place-1
        return res