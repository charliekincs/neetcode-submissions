class Solution:
    def getSum(self, a: int, b: int) -> int:
        carry = 0
        res = 0
        for i in range(32):
            a_bit = (a >> i) & 1
            b_bit = (b >> i) & 1
            res |= (a_bit ^ b_bit ^ carry) << i
            if a_bit & b_bit or a_bit & carry or b_bit & carry:
                carry = 1
            else:
                carry = 0
        if res >> 31:
            res = ~(res ^ 0xFFFFFFFF)
        return res
