class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m = len(nums1)
        n = len(nums2)

        left = 0
        right = m

        while left <= right:

            p1 = (left + right) // 2
            p2 = (m + n + 1) // 2 - p1

            if p1 == 0:
                l1 = float('-inf')
            else:
                l1 = nums1[p1 - 1]

            if p1 == m:
                r1 = float('inf')
            else:
                r1 = nums1[p1]

            if p2 == 0:
                l2 = float('-inf')
            else:
                l2 = nums2[p2 - 1]

            if p2 == n:
                r2 = float('inf')
            else:
                r2 = nums2[p2]

            if l1 <= r2 and l2 <= r1:

                if (m + n) % 2 == 0:

                    if l1 > l2:
                        left_max = l1
                    else:
                        left_max = l2

                    if r1 < r2:
                        right_min = r1
                    else:
                        right_min = r2

                    return (left_max + right_min) / 2

                else:

                    if l1 > l2:
                        return l1
                    else:
                        return l2

            elif l1 > r2:
                right = p1 - 1

            else:
                left = p1 + 1