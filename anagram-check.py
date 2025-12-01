"""
Docstring for dsa_practice.anagram-check

Given two strings s and t, return True if the two strings are anagrams of each other,
otherwise return False.

An anagram is a string that contains the exact same characters as another string,
but the order of the characters can be different.

Examples:
    s = "racecar", t = "carrace"  -> True
    s = "jar",     t = "jam"      -> False

Notes:
- This module contains two approaches:
  1) Sorting-based (general, works for any characters)
  2) Hash-table / counting (O(n) but assumes lowercase English letters 'a'..'z')

Complexity:
- Sorting approach: Time O(n log n), Space O(n)
- Counting approach: Time O(n), Space O(1) (26-size array) assuming only lowercase a-z
"""

class Solution:
    """
    Solution using sorting.

    Approach:
    - Convert each string to a list of characters, sort them and compare.
    - Works for any characters (letters, digits, punctuation), and is case-sensitive.

    Time complexity: O(n log n) due to sorting
    Space complexity: O(n) for the sorted lists
    """

    def isAnagram(self, s: str, t: str) -> bool:
        # Sorted character lists will be identical iff s and t are anagrams.
        schar = sorted(list(s))
        tchar = sorted(list(t))
        if schar == tchar:
            return True
        else:
            return False

# Warning: The class below has the same name `Solution` in the original file and will
# overwrite the previous definition if both are present. If you want both available
# simultaneously, rename one of the classes (e.g., SolutionCount).
#
# The following implementation is an alternative faster approach for a specific
# constrained input (only lowercase English letters).

class Solution:
    """
    Solution 2: Hash Table (Counting using fixed-size array for 'a'..'z').

    Approach:
    - If lengths differ, they cannot be anagrams.
    - Use an array of size 26 to count occurrences of each character in s and t
      by incrementing for s[i] and decrementing for t[i].
    - If all counts are zero at the end, the strings are anagrams.

    Assumptions:
    - Strings contain only lowercase letters 'a'..'z'. If input can include other
      characters, either filter/normalize them first or use a dictionary instead.

    Time complexity: O(n)
    Space complexity: O(1) (fixed 26-size array)
    """

    def isAnagram(self, s: str, t: str) -> bool:
        # Quick length check
        if len(s) != len(t):
            return False

        # Counting array for 26 lowercase letters
        count = [0] * 26

        for i in range(len(s)):
            # Map char to index 0..25
            # Note: this will raise for characters outside 'a'..'z' or produce
            # incorrect results if input has uppercase letters.
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1

        # If any count differs from zero, s and t are not anagrams
        for val in count:
            if val != 0:
                return False
        return True