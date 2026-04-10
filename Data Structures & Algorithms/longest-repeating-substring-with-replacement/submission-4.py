class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        left = 0
        max_freq = 0
        max_length = 0

        for right in range(len(s)):
            current = s[right]
            counts[current] = counts.get(current, 0) + 1
            max_freq = max(max_freq, counts[current])

            while (right - left + 1) - max_freq > k:
                counts[s[left]] -= 1
                left += 1

            max_length = max(max_length, right - left + 1)

        return max_length