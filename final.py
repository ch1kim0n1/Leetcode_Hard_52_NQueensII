class Solution(object):
    def totalNQueens(self, n):
        mask = (1 << n) - 1

        def dfs(cols, diag1, diag2):
            if cols == mask:
                return 1

            count = 0
            available = mask & ~(cols | diag1 | diag2)

            while available:
                bit = available & -available
                available -= bit
                count += dfs(
                    cols | bit,
                    ((diag1 | bit) << 1) & mask,
                    (diag2 | bit) >> 1
                )

            return count

        total = 0
        half = n // 2

        for col in range(half):
            bit = 1 << col
            total += dfs(
                bit,
                (bit << 1) & mask,
                bit >> 1
            )

        total *= 2

        if n % 2 == 1:
            bit = 1 << half
            total += dfs(
                bit,
                (bit << 1) & mask,
                bit >> 1
            )

        return total
