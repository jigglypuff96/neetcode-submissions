class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        dp = [[False] * n for _ in range(n)]

        # start = 0
        # max_length = 0
        count = 0
        prev_found = True

        for length in range(1, n + 1):
            found = False

            for left in range(n - length + 1):
                right = left + length - 1

                if length == 1:
                    dp[left][right] = True
                elif length == 2:
                    dp[left][right] = s[left] == s[right]
                else:
                    dp[left][right] = (
                        s[left] == s[right]
                        and dp[left + 1][right - 1]
                    )

                if dp[left][right]:
                    found = True
                    # start = left
                    # max_length = length
                    count += 1


            # Early Return
            if not found and not prev_found:
                # return s[start:start + max_length]
                return count

            prev_found = found

        # return s[start:start + max_length]
        return count
