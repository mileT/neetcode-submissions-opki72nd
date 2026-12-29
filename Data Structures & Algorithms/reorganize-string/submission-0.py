class Solution:
    def reorganizeString(self, s: str) -> str:
        freq = [0] * 26
        for char in s:
            freq[ord(char) - ord('a')] += 1

        maxFreq = max(freq)
        if maxFreq > (len(s) + 1) // 2:
            return ""
        
        result = []
        while len(result) < len(s):
            maxIndex = freq.index(max(freq))
            char = chr(maxIndex + ord('a'))
            result.append(char)
            freq[maxIndex] -= 1
            if freq[maxIndex] == 0:
                continue

            temp = freq[maxIndex]
            freq[maxIndex] = float("-inf")
            nextMaxIndex = freq.index(max(freq))
            nextChar = chr(nextMaxIndex + ord('a'))
            result.append(nextChar)
            freq[maxIndex] = temp
            freq[nextMaxIndex] -= 1

        return ''.join(result)
        