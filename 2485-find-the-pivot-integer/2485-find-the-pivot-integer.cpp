class Solution {
public:
    int pivotInteger(int n) {
        int left = 1;
        int right = n;
        int totalLeft = 1;
        int totalRight = n;
        while (left < right) {
            if (totalLeft < totalRight) {
                totalLeft += ++left;
            } else {
                totalRight += --right;
            }
        }
        return totalLeft == totalRight ? left : -1;
    }
};