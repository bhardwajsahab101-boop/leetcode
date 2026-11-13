class Solution:
    def isPalindrome(self, x: int) -> bool:
        """
        Determine whether an integer is a palindrome without converting to a string.

        Approach: Reverting Half of the Number
        - If x < 0, it cannot be a palindrome (e.g. -121 -> 121-).
        - If the last digit of x is 0, the first digit must also be 0, which only happens if x == 0.
        - Reverse the second half of the digits and compare it with the first half.
        - When x <= reverted_number, we have processed at least half the digits.

        Time Complexity: O(log10(x)) - We divide the input by 10 in every iteration.
        Space Complexity: O(1) - Only integer variables are used.
        """
        # Special cases:
        # 1. Negative numbers are not palindromes.
        # 2. Numbers ending with 0 (except 0 itself) cannot be palindromes.
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reverted_number = 0
        while x > reverted_number:
            reverted_number = reverted_number * 10 + (x % 10)
            x //= 10

        # When the length of x is odd, we can eliminate the middle digit by reverted_number // 10.
        # For example, for 12321: at the end of loop, x = 12, reverted_number = 123.
        # The middle digit 3 doesn't affect palindrome status.
        return x == reverted_number or x == reverted_number // 10


if __name__ == "__main__":
    sol = Solution()

    # LeetCode Examples
    assert sol.isPalindrome(121) is True, "Test 1 Failed"
    assert sol.isPalindrome(-121) is False, "Test 2 Failed"
    assert sol.isPalindrome(10) is False, "Test 3 Failed"

    # Additional Edge Cases
    assert sol.isPalindrome(0) is True, "Test 4 (Zero) Failed"
    assert sol.isPalindrome(7) is True, "Test 5 (Single Digit) Failed"
    assert sol.isPalindrome(1221) is True, "Test 6 (Even Length Palindrome) Failed"
    assert sol.isPalindrome(12321) is True, "Test 7 (Odd Length Palindrome) Failed"
    assert sol.isPalindrome(123) is False, "Test 8 (Non-palindrome) Failed"
    assert sol.isPalindrome(1001) is True, "Test 9 (Zeros Inside) Failed"
    assert sol.isPalindrome(1000) is False, "Test 10 (Ending Zeros) Failed"
    assert sol.isPalindrome(2147483647) is False, "Test 11 (INT_MAX) Failed"

    print("All Python test cases passed successfully!")
