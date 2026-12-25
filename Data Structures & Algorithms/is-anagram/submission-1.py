class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        frequency = [0] * 26
        for char in s:
            index = ord(char) - ord('a')
            frequency[index] += 1
        
        for char in t:
            index = ord(char) - ord('a')
            if frequency[index] <= 0:
                return False
            frequency[index] -= 1

        return sum(frequency) == 0