from typing import List

class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        # Bulbs are numbered 1 to 100, initially all off (0)
        state = [0] * 101
        
        # Flip the state (0 -> 1 or 1 -> 0) for each toggle
        for b in bulbs:
            state[b] ^= 1
            
        # Collect indices that remain on (1), naturally sorted
        return [i for i, is_on in enumerate(state) if is_on]
