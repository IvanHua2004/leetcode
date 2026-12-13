class Solution {
public:
    int pivotIndex(vector<int>& nums) {
        int total = 0;
        for (int num : nums) {
            total += num;
        }

        int totalLeft = 0;
        for (int i = 0; i < nums.size(); i++) {
            int totalRight = total - totalLeft - nums[i];
            if (totalLeft == totalRight) {
                return i;
            }
            totalLeft += nums[i];
        }
        return -1;
    }
};