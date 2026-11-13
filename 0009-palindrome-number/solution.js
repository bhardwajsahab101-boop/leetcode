/**
 * @param {number} x
 * @return {boolean}
 */
var isPalindrome = function(x) {
    // Negative numbers and non-zero numbers ending with 0 cannot be palindromes
    if (x < 0 || (x % 10 === 0 && x !== 0)) {
        return false;
    }

    let revertedNumber = 0;
    while (x > revertedNumber) {
        revertedNumber = revertedNumber * 10 + (x % 10);
        x = Math.floor(x / 10);
    }

    // For even number of digits: x === revertedNumber
    // For odd number of digits: x === Math.floor(revertedNumber / 10)
    return x === revertedNumber || x === Math.floor(revertedNumber / 10);
};

// Unit tests
if (require.main === module) {
    const testCases = [
        [121, true],
        [-121, false],
        [10, false],
        [0, true],
        [7, true],
        [1221, true],
        [12321, true],
        [123, false],
        [1001, true],
        [1000, false],
        [2147483647, false],
    ];

    for (const [input, expected] of testCases) {
        const result = isPalindrome(input);
        if (result !== expected) {
            console.error(`Test failed for input ${input}: expected ${expected}, got ${result}`);
            process.exit(1);
        }
    }

    console.log("All JavaScript test cases passed successfully!");
}

module.exports = isPalindrome;
