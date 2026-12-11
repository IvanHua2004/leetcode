class Solution:
    def compress(self, chars: list[str]) -> int:
        s = ""
        last = chars[0]
        count = 0
        for i, char in enumerate(chars):
            if char == last:
                count += 1
            else:
                s += last + (str(count) if count > 1 else "") 
                last = chars[i]
                count = 1
        s += last + (str(count) if count > 1 else "")
        

        for i in range(len(s)):
            chars[i] = s[i]
        
        del chars[len(s):len(chars)]


        return len(chars)
             