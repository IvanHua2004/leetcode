class Solution {
public:
    bool uniqueOccurrences(vector<int>& arr) {
        unordered_map<int, int> dictionary;
        unordered_set<int> set;

        for (auto &i : arr) {
            if (!dictionary.contains(i)) {
                dictionary[i] = 1;
            } else {
                dictionary[i]++;
            }
        }

        for (const auto &[key, value] : dictionary) {
            if (set.contains(value)) {
                return false;
            } 
            set.insert(value);
        }
        return true;
    }
};