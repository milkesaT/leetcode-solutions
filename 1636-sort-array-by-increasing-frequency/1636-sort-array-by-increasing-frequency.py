class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        freq = {}

        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1

        sorted_keys = sorted(freq, key=lambda x: (freq[x], -x))

        result = []

        for num in sorted_keys:
            for i in range(freq[num]):
                result.append(num)

        return result