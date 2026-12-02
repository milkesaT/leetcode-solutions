class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        freq = {}
        for x in arr:
            if x in freq:
                freq[x] += 1
            else:
                freq[x] = 1
        if(len(set(freq.values()))==len(freq.values())):
            return True
        else:
            return False

