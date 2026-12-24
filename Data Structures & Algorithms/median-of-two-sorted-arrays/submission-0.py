class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        INF = float('inf')

        # nums1 = le plus petit des deux tableaux
        if len(nums2) < len(nums1):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        half = (m + n + 1) // 2
        l, r = 0, m

        while l <= r:
            i = (l + r) // 2
            j = half - i

            left1  = nums1[i - 1] if i > 0 else -INF
            right1 = nums1[i]     if i < m else INF
            left2  = nums2[j - 1] if j > 0 else -INF
            right2 = nums2[j]     if j < n else INF

            if left1 <= right2 and left2 <= right1:
                if (m + n) % 2 == 1:
                    return max(left1, left2)
                return (max(left1, left2) + min(right1, right2)) / 2
            elif left1 > right2:
                r = i - 1
            else:
                l = i + 1