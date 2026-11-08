class Solution:
    def trap(self, height: List[int]) -> int:
        water = 0
        start = 0
        end = len(height) - 1
        maxStart = 0
        maxEnd = 0

        while start < end:
            if height[start] > maxStart:
                maxStart = height[start]
            if height[end] > maxEnd:
                maxEnd = height[end]
            
            if maxStart <= maxEnd:
                water+= maxStart - height[start]
                start+=1
            else:
                water+= maxEnd - height[end]
                end-=1
        
        return water