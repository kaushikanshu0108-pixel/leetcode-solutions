class Solution:
    def addOperators(self, num: str, target: int) -> list[str]:
        result = []

        def dfs(index, path, value, last):
            if index == len(num):
                if value == target:
                    result.append(path)
                return

            for i in range(index, len(num)):
                if i > index and num[index] == '0':
                    break

                s = num[index:i + 1]
                n = int(s)

                if index == 0:
                    dfs(i + 1, s, n, n)
                else:
                    dfs(i + 1, path + "+" + s,
                        value + n, n)

                    dfs(i + 1, path + "-" + s,
                        value - n, -n)

                    dfs(i + 1, path + "*" + s,
                        value - last + last * n,
                        last * n)

        dfs(0, "", 0, 0)
        return result