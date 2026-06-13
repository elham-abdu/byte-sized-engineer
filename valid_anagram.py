class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = {}

        # count letters in s
        for char in s:
            count[char] = count.get(char, 0) + 1

        # remove letters using t
        for char in t:
            count[char] = count.get(char, 0) - 1

        # check if all are zero
        for value in count.values():
            if value != 0:
                return False

        return True
