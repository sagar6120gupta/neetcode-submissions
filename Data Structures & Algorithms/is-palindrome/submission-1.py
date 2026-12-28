class Solution:
    def isPalindrome(self, s: str) -> bool:
        string=""
        for ch in s:
            if ch.isalnum()==True:
                string+=ch.lower()
        return string==string[::-1]