class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []
        for op in operations:
            if op.removeprefix('-').isdigit():
                scores.append(int(op))
            if op == '+' and len(scores) > 1:
                scores.append(int(scores[-1]) + int(scores[-2]))
            if op == 'C' and scores:
                scores.pop()
            if op == 'D':
                scores.append(int(scores[-1]) * 2)
        
            print(scores)
        return sum(scores)