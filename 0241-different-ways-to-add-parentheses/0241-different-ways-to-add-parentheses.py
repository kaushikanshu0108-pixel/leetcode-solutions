class Solution:
    def diffWaysToCompute(self, expression: str) -> list[int]:
        memo = {}

        def solve(s):
            if s in memo:
                return memo[s]

            results = []

            for i, ch in enumerate(s):
                if ch in "+-*":
                    left = solve(s[:i])
                    right = solve(s[i + 1:])

                    for a in left:
                        for b in right:
                            if ch == "+":
                                results.append(a + b)
                            elif ch == "-":
                                results.append(a - b)
                            else:
                                results.append(a * b)

            if not results:
                results.append(int(s))

            memo[s] = results
            return results

        return solve(expression)