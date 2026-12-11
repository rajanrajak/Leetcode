class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen = {}
        left = 0
        max_length = 0

        for right in range(len(s)):
            ch = s[right]

            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1

            last_seen[ch] = right

            current_length = right - left + 1

            if current_length > max_length:
                max_length = current_length

        return max_length