class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqArr = dict()
        for num in nums:
            freqArr[num] = freqArr.get(num,0) + 1

        results = []

        sorted_by_value = sorted(freqArr.items(), key=lambda item: item[1], reverse=True)
        
        return [num for num, frequency in sorted_by_value[:k]]




        