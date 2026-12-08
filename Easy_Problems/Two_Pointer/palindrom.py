# Check Palindrome (Two Pointers)
# A palindrome is a word or string that reads the same from left to right and right to left.

# 2. Logic — Two Pointers
# We'll use two pointers:
# - left → Starts from index 0.
# - right → Starts from the last index (len(str) - 1).

# Approach:
# 1. Compare the characters at left and right.
# 2. If both characters are different, return False.
# 3. If they are equal, move left one step forward and right one step backward.
# 4. Continue until left >= right.
# 5. If all characters match, return True.



                    # *****Code*****

def isPalindrom(s):
    left = 0
    right = len(s) - 1

    while(left < right):
        if s[left] != s[right]:
            return False

        left += 1
        right -= 1
    return True

print(isPalindrom("racecar"))
print(isPalindrom("hello"))



# - Complexity Analysis
# - Time Complexity: \(O(n)\) — We check at most half the string.
# - Space Complexity: \(O(1)\) — We use only two pointers.
