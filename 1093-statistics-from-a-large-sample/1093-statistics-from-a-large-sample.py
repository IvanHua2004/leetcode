class Solution:
    def sampleStats(self, count: list[int]) -> list[float]:
        total = sum(count)
        present = [k for k, c in enumerate(count) if c > 0]

        minimum = present[0]
        maximum = present[-1]
        mean = sum(k * c for k, c in enumerate(count)) / total
        mode = count.index(max(count))

        def kth(pos):               
            seen = 0
            for k, c in enumerate(count):
                seen += c
                if seen >= pos:
                    return k

        median = (kth((total + 1) // 2) + kth(total // 2 + 1)) / 2

        return [float(minimum), float(maximum), mean, median, float(mode)]