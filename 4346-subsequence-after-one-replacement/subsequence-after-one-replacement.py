class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        if n > m:
            return False

        pref = [-1] * n
        suff = [-1] * n

        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j < m:
                pref[i] = j
                j += 1

        if pref[n - 1] != -1:
            return True

        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j >= 0:
                suff[i] = j
                j -= 1

        for i in range(n):
            left = -1 if i == 0 else pref[i - 1]
            right = m if i == n - 1 else suff[i + 1]

            if (i == 0 or left != -1) and (i == n - 1 or right != -1):
                if left + 1 < right:
                    return True

        return False