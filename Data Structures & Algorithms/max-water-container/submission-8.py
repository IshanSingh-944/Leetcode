class Solution:
    def maxArea(self, arr: List[int]) -> int:
        left = 0
        right = len(arr) - 1
        water = 0
        while left < right:
            h = min(arr[left],arr[right])
            hold = h * (right - left )
            water = max(water , hold)
            if arr[left] < arr[right]:
                left += 1
            else: right -= 1
        return water