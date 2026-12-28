from typing import List

class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * n
        
        # Mark intervals illuminated by existing working bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                if right + 1 < n:
                    diff[right + 1] -= 1
                    
        # Sweep through the road to count unlit stretches
        coverage = 0
        unlit_streak = 0
        ans = 0
        
        for delta in diff:
            coverage += delta
            if coverage == 0:
                unlit_streak += 1
            else:
                # Each new bulb covers up to 3 consecutive positions (j-1, j, j+1)
                ans += (unlit_streak + 2) // 3
                unlit_streak = 0
                
        # Handle any remaining unlit stretch at the end of the road
        ans += (unlit_streak + 2) // 3
        
        return ans
