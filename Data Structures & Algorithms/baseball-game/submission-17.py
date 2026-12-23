class Solution:
    def calPoints(self, operations: List[str]) -> int:

        total = 0
        record = []

        for i in operations:
            if i == "+":
                record.append(record[-1] + record[-2])
            elif i == "D":
                record.append(2 * record[-1])
                pass
            elif i == "C":
                record.pop()
            else:
                record.append(int(i))

        for i in record:
            total += i
        return(total)