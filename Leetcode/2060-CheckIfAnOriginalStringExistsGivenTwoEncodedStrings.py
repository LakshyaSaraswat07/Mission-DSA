from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            # Base case: both strings are completely processed
            if i == n1 and j == n2:
                return diff == 0

            # Case 1: s1[i] is a digit -> parse up to 3 consecutive digits as a wildcard length
            if i < n1 and s1[i].isdigit():
                val = 0
                for k in range(i, min(i + 3, n1)):
                    if s1[k].isdigit():
                        val = val * 10 + int(s1[k])
                        if dp(k + 1, j, diff + val):
                            return True
                    else:
                        break
                return False

            # Case 2: s2[j] is a digit -> parse up to 3 consecutive digits as a wildcard length
            if j < n2 and s2[j].isdigit():
                val = 0
                for k in range(j, min(j + 3, n2)):
                    if s2[k].isdigit():
                        val = val * 10 + int(s2[k])
                        if dp(i, k + 1, diff - val):
                            return True
                    else:
                        break
                return False

            # Case 3: Both pointers are at letters (or end of string), consume pending wildcards
            if diff > 0:
                # s1 has more pending wildcards; match one with a letter in s2
                return j < n2 and dp(i, j + 1, diff - 1)
            if diff < 0:
                # s2 has more pending wildcards; match one with a letter in s1
                return i < n1 and dp(i + 1, j, diff + 1)

            # Case 4: diff == 0 and both point to letters; they must match directly
            return i < n1 and j < n2 and s1[i] == s2[j] and dp(i + 1, j + 1, 0)

        return dp(0, 0, 0)
