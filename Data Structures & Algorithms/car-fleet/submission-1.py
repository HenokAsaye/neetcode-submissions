class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        stack = []
        n = len(cars)
        for i in range(n):
            time = (target - cars[i][0]) / cars[i][1]
            if stack and stack[-1] < time:
                stack.append(time)
            elif not stack:
                stack.append(time)
            else:
                continue

        return len(stack)