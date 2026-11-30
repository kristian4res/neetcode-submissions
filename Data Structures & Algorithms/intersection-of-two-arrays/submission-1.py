class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        nums1.sort()  # In-place sort: O(1) space
        nums2.sort()  # In-place sort: O(1) space
        res = []

        def binary_search(target):
            left, right = 0, len(nums2) - 1
            while left <= right:
                mid = left + (right - left) // 2
                if nums2[mid] == target:
                    return True
                elif nums2[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return False

        for i in range(len(nums1)):
            # Skip duplicates in nums1 WITHOUT using a set!
            if i > 0 and nums1[i] == nums1[i - 1]:
                continue
            
            if binary_search(nums1[i]):
                res.append(nums1[i])

        return res