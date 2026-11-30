class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_index = {}
        res = []

        for i, char in enumerate(s):
            last_index[char] = i

        start = 0
        end = 0

        for i, char in enumerate(s):
            end = max(end, last_index[char])
            
            if i == end:
                res.append(end - start + 1)
                start = end + 1

        return res

        