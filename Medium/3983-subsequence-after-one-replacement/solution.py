class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m > n:
            return False

        # left[i]: index in t of the last matched char of s[0..i-1], or -1 if i == 0
        # If s[0..i-1] cannot be matched, left[i] = n
        left = [n] * m
        ti = 0
        for i in range(m):
            if i == 0:
                left[0] = -1
            else:
                while ti < n and t[ti] != s[i - 1]:
                    ti += 1
                if ti == n:
                    break
                left[i] = ti
                ti += 1

        # If all of s was matched in order, return True immediately
        if i == m - 1:
            temp = ti
            while temp < n and t[temp] != s[-1]:
                temp += 1
            if temp < n:
                return True

        # right[i]: index in t of the first matched char of s[i+1..m-1], or n if i == m - 1
        # If s[i+1..m-1] cannot be matched, right[i] = -1
        right = [-1] * m
        tj = n - 1
        for i in range(m - 1, -1, -1):
            if i == m - 1:
                right[m - 1] = n
            else:
                while tj >= 0 and t[tj] != s[i + 1]:
                    tj -= 1
                if tj < 0:
                    break
                right[i] = tj
                tj -= 1

        # Check if any index i has a valid prefix, valid suffix, and >= 1 slot in between
        for i in range(m):
            if left[i] != n and right[i] != -1:
                if left[i] + 2 <= right[i]:
                    return True

        return False
