class Solution {
public:
    int nthUglyNumber(int n) {
        vector<int> ugly(n);
        ugly[0] = 1;
        int i2 = 0, i3 = 0, i5 = 0;

        for (int k = 1; k < n; k++) {
            int first = ugly[i2] * 2;
            int second = ugly[i3] * 3;
            int third = ugly[i5] * 5;

            int next = min({first, second, third});
            ugly[k] = next;

            if (next == first) i2++;
            if (next == second) i3++;
            if (next == third) i5++;
        }
        return ugly[n-1];

    }
};