from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Count the frequency of each distinct character in s
        freqs = sorted(Counter(s).values())
        
        # If there are already at most k distinct characters, no deletions are needed
        if len(freqs) <= k:
            return 0
            
        # Sum the frequencies of the (len(freqs) - k) least frequent characters
        return sum(freqs[:-k])
