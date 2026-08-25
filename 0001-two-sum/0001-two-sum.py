class Solution(object):
    def twoSum(self, nums, target):
        rlist = []
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] + nums[j] == target:
                    rlist.append(j)
                    rlist.append(i)
                    break
        return rlist

        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        