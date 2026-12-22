class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        expectedSum=0
        for i in range(len(nums)+1):
            expectedSum+=i

        actualSum=0
        for n in nums:
            actualSum+=n

        return expectedSum-actualSum


        