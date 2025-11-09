#!/usr/bin/env python3
from typing import List

def max_area(height: List[int]) -> int:
    left, right = 0, len(height) - 1
    max_water = 0
    while left < right:
        width = right - left
        area = min(height[left], height[right]) * width
        max_water = max(max_water, area)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return max_water

if __name__ == "__main__":
    sample = [1,8,6,2,5,4,8,3,7]
    print("Input:", sample)
    print("Maximum water area:", max_area(sample))
