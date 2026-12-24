class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num]=freq.get(num,0)+1
        arr = []
        for i in range(0,k):
            maxN = max(freq, key=freq.get)
            freq.pop(maxN)
            arr.append(maxN)
        return arr