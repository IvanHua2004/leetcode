class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False
        
        dict1 = {}
        dict2 = {}

        for i in word1:
            if i not in dict1:
                dict1[i] = 1
            else:
                dict1[i] += 1

        for i in word2:
            if i not in dict2:
                dict2[i] = 1
            else:
                dict2[i] += 1
        
        if dict1.keys() != dict2.keys():
            return False
        
        return sorted(dict1.values()) == sorted(dict2.values())