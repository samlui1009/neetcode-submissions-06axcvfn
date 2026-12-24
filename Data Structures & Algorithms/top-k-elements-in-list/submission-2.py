class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = Counter(nums)

        pairs = []

        for num, freq in freqs.items():
            pairs.append((freq, num))

        # Sort the pairs list, which contains tuple elements in the form of frequency and 
        # number. We then sort it in descending order, so elements that have the 
        # highest frequency comes first.
        pairs.sort(reverse = True)

        res = []

        for i in range(0, k, 1):
            res.append(pairs[i][1])

        return res