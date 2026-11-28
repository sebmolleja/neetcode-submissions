class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, longest = 0, 0
        curr = set()
        
        for r in range(len(s)):
            while s[r] in curr:
                curr.remove(s[l])
                l += 1
            curr.add(s[r])
            longest = max(longest, r - l + 1)

        return longest
            


    """
    zxyzxyz
    l
    r


    """