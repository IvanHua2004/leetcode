class Solution {
public:
    vector<vector<int>> findDifference(vector<int>& nums1, vector<int>& nums2) {
        vector<vector<int>> ans;
        unordered_set<int> set1;
        unordered_set<int> set2;

        for (auto &num : nums1) {
            set1.insert(num);
        }

        for (auto &num : nums2) {
            set2.insert(num);
        }

        vector<int> first;
        vector<int> second;
        
        for (auto &num : set1) {
            if (!set2.contains(num)) {
                first.push_back(num);
            }
        }

        for (auto &num : set2) {
            if (!set1.contains(num)) {
                second.push_back(num);
            }
        }

        ans.push_back(first);
        ans.push_back(second);

        return ans;
    }
};