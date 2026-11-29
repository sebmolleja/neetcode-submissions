class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        pairs = list(zip(position, speed))
        pairs.sort(reverse=True)

        for p, s in pairs:
            time = (target - p) / s
            stack.append(time)
            while len(stack) >= 2 and stack[-2] >= stack[-1]:
                stack.pop()

        return len(stack)

       


    """
    target = 10, position = [4,1,0,7], speed = [2,2,1,1]

    pairs = zip(position, speed)

    ((0,1), (1, 2), (4, 2), (7, 1))

    """
