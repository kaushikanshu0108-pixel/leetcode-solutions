class Solution:
    def splitListToParts(self, head, k):
        length = 0
        curr = head

        while curr:
            length += 1
            curr = curr.next

        base = length // k
        extra = length % k

        result = []
        curr = head

        for i in range(k):
            size = base + (1 if i < extra else 0)

            part_head = curr

            for _ in range(size - 1):
                if curr:
                    curr = curr.next

            if curr:
                next_part = curr.next
                curr.next = None
                curr = next_part

            result.append(part_head)

        return result