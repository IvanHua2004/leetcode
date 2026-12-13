class Solution {
public:
    bool closeStrings(string word1, string word2) {
        if (word1.length() != word2.length()) {
            return false;
        }
        unordered_map<char, int> dict1;
        unordered_map<char, int> dict2;

        for (auto &i : word1) {
            dict1[i]++;
        }

        for (auto &i : word2) {
            dict2[i]++;
        }

        for (const auto &[key, value] : dict1) {
            if (!dict2.contains(key)) {
                return false;
            }
        }

        vector<int> vec1;
        vector<int> vec2;
        for (const auto &[key, value] : dict1) {
            vec1.push_back(value);
        }
        for (const auto &[key, value] : dict2) {
            vec2.push_back(value);
        }
        sort(vec1.begin(), vec1.end());
        sort(vec2.begin(), vec2.end());

        return vec1 == vec2;


    }
};