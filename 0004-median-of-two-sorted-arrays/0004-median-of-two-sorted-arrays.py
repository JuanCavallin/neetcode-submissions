class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # Need to use binary search to find where to sort, keeping two halves and returning the rightmost of left half. Don't actually have to modify the arrays
        # Return output as a float
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        low = 0
        high = len(nums1)
        total = len(nums1) + len(nums2)
        half = (total + 1) // 2  
        
        while low <= high:
            mid = (low + high) // 2
            remainder = half - mid

            A_left = nums1[mid - 1] if mid > 0 else float("-inf")
            A_right = nums1[mid] if mid < len(nums1) else float("inf")
            B_left = nums2[remainder - 1] if remainder > 0 else float("-inf")
            B_right = nums2[remainder] if remainder < len(nums2) else float("inf")

            if A_left <= B_right and B_left <= A_right:
                if total % 2 == 1:
                    return max(A_left, B_left)
                
                return (max(A_left, B_left) + min(A_right, B_right)) / 2
            elif A_left > B_right:
                high = mid - 1
            else:
                low = mid + 1

        #if total % 2 == 1:
        #    return max(A_left, B_left)
        #return float(A_left + B_right) / 2
    