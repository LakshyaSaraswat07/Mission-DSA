class Solution:
    def appealSum(self, s: str) -> int:
        total_appeal = 0
        current_appeal = 0
        # Track the last seen index for each lowercase English letter ('a' to 'z')
        last_seen = [-1] * 26

        for i, char in enumerate(s):
            char_idx = ord(char) - ord('a')
            
            # Adding s[i] increases the appeal by 1 for all substrings starting 
            # strictly after the previous occurrence of s[i] up to index i.
            current_appeal += i - last_seen[char_idx]
            
            # Add the sum of appeals of all substrings ending at index i
            total_appeal += current_appeal
            
            # Update the last seen position of the current character
            last_seen[char_idx] = i

        return total_appeal
