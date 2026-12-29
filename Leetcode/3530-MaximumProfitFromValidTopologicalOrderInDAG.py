from typing import List

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # Optimization: If there are no dependencies, sort scores ascending 
        # so the largest scores get multiplied by the largest positions.
        if not edges:
            score.sort()
            return sum(s * (i + 1) for i, s in enumerate(score))
        
        # need[i] stores a bitmask of all prerequisites that must come before node i
        need = [0] * n
        for u, v in edges:
            need[v] |= (1 << u)
            
        max_mask = 1 << n
        # dp[mask] = max profit achievable using the exact subset of nodes in mask
        dp = [-1] * max_mask
        dp[0] = 0
        
        for mask in range(max_mask):
            curr_profit = dp[mask]
            if curr_profit == -1:
                continue
                
            # Next node placed will be at 1-based position: number of set bits + 1
            pos = mask.bit_count() + 1
            
            # Find all unvisited nodes whose prerequisites are satisfied
            for i in range(n):
                if not (mask & (1 << i)) and (mask & need[i]) == need[i]:
                    new_mask = mask | (1 << i)
                    new_profit = curr_profit + score[i] * pos
                    if new_profit > dp[new_mask]:
                        dp[new_mask] = new_profit
                        
        return dp[max_mask - 1]
