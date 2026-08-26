class Solution(object):
    def intersect(self, nums1, nums2):
        ans = []
        count = collections.Counter(nums1)
        for num in nums2:
            if count[num] > 0:
                ans.append(num)
                count[num] -= 1

        return ans
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        