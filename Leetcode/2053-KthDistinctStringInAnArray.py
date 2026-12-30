from collections import Counter
from typing import List


class Solution:

  def kthDistinct(self, arr: List[str], k: int) -> str:
    # Step 1: Count occurrences of each string
    count = Counter(arr)

    # Step 2: Iterate in original order and track distinct strings
    for s in arr:
      if count[s] == 1:
        k -= 1
        if k == 0:
          return s

    return ""
