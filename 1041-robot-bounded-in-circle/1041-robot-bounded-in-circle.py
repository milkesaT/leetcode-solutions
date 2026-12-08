class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        x = 0
        y = 0
        direction = 0
        for i in instructions:
            if i == "G":
                if direction == 0:
                    y += 1
                elif direction == 1:
                    x += 1
                elif direction == 2:
                    y -= 1
                else:
                    x -= 1
            elif i == "L":
                direction = (direction + 3) % 4

            elif i == "R":
                direction = (direction + 1) % 4
        return (x == 0 and y == 0) or direction != 0
