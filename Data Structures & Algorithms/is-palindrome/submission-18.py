class Solution:
    def isPalindrome(self, s: str) -> bool:
        isPalindrome = True

        s = ''.join(c.lower() for c in s if c.isalnum())
        print(s)
        stringLength = len(s)
        maxLength = stringLength // 2 # would have one more check if even, that is ok
        head,tail = 0, stringLength - 1 # at the beginning
        
        while isPalindrome and head < maxLength:
            isPalindrome = s[head] == s[tail]
            head += 1
            tail -= 1
        
        return isPalindrome