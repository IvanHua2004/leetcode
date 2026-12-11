class Solution:
    def reverseVowels(self, s: str) -> str:
        arr = []
        res = ""
        vowels = "aeiouAEIOU"
        for letter in s:
            if letter in vowels:
                arr.append(letter)
        
        for letter in s:
            if letter not in vowels:
                res += letter
            else:
                res += arr.pop()
        
        return res