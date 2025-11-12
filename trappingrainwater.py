def trap(height):
    if not height or len(height) < 3:
        return 0
    n = len(height)
    if n < 1 or n > 2 * 10**4:
        return 0  
    for h in height:
        if h < 0 or h > 3 * 10**4:
            return 0  
    left, right = 0, n - 1
    left_max, right_max = height[left], height[right]
    water = 0
    while left < right:
        if left_max < right_max:
            left += 1
            left_max = max(left_max, height[left])
            water += left_max - height[left]
        else:
            right -= 1
            right_max = max(right_max, height[right])
            water += right_max - height[right]
    return water
n = int(input("Enter number of bars: "))
heights = list(map(int, input("Enter the heights separated by spaces: ").split()))
result = trap(heights)
print("Total trapped water:", result)