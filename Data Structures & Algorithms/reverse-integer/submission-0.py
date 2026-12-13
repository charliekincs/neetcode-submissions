class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        MIN = -2147483648
        MAX = 2147483647
        while x:
            digit = int(math.fmod(x, 10))
            x = int(x / 10)

            if res > MAX // 10 or res < int(MIN / 10):
                return 0
            if res == int(MAX // 10) and digit > MAX % 10:
                return 0
            if res == int(MIN / 10) and digit < math.fmod(MIN, 10):
                return 0
            res = res * 10 + digit
        return res
