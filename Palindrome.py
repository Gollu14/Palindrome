# function to check the string is a palindrome
def checkPalindrome(s):
    # ignoring the case
    s = s.lower()
    rev_string = reverse(s)
    if s == rev_string:
        return True
    else:
        return False
    
#driver code
inp = input("Enter String: ")
print(checkPalindrome(inp))