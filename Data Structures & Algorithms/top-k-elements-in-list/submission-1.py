class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # base case
        if len(nums) == 0:
          return []

        
        counts = Counter(nums)
        return [item for item, _ in counts.most_common(k)]