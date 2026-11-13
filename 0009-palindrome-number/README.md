# [9. Palindrome Number](https://leetcode.com/problems/palindrome-number/)

**Difficulty:** Easy  
**Topics:** Math  

---

## Problem Statement

Given an integer `x`, return `true` if `x` is a palindrome, and `false` otherwise.

### Examples

**Example 1:**
```text
Input: x = 121
Output: true
Explanation: 121 reads as 121 from left to right and from right to left.
```

**Example 2:**
```text
Input: x = -121
Output: false
Explanation: From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.
```

**Example 3:**
```text
Input: x = 10
Output: false
Explanation: Reads 01 from right to left. Therefore it is not a palindrome.
```

### Constraints

- `-2^31 <= x <= 2^31 - 1`

### Follow-up

Could you solve it without converting the integer to a string?

---

## Solution & Intuition

### Approach: Revert Half of the Number (Without String Conversion)

#### 1. Edge Cases
- **Negative numbers (`x < 0`):** Due to the minus sign `-`, any negative number (e.g., `-121` -> `121-`) can never be a palindrome.
- **Trailing zeroes (`x % 10 == 0 and x != 0`):** If the last digit is `0`, the first digit must also be `0` for it to be a palindrome. The only number satisfying this is `0` itself.

#### 2. Reversing Half
Instead of reversing the whole number (which could theoretically overflow a 32-bit integer in languages like C/C++ or Java), we only reverse the **last half** of the digits:
- As long as `x > reverted_number`, we take the last digit of `x` (`x % 10`), append it to `reverted_number`, and divide `x` by `10`.
- When `x <= reverted_number`, we have processed at least half the digits.

#### 3. Checking Palindrome Condition
- **Even length (e.g., `1221`):** At the end, `x = 12`, `reverted_number = 12`. Return `x == reverted_number`.
- **Odd length (e.g., `12321`):** At the end, `x = 12`, `reverted_number = 123`. The middle digit doesn't affect palindrome status, so we compare `x == reverted_number // 10`.

---

## Complexity Analysis

- **Time Complexity:** $\mathcal{O}(\log_{10} x)$  
  In each iteration, we divide the input by `10`, taking approximately $\frac{1}{2} \log_{10}(x)$ iterations.
- **Space Complexity:** $\mathcal{O}(1)$  
  Only a few integer variables are used. No string conversion or additional dynamic memory.
