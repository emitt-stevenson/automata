from Space import Space

class Rover:

    directions = {
        "N": (0, 1),
        "E": (1, 0),
        "S": (0, -1),
        "W": (-1, 0)
    }

    def __init__(self, space: Space, x=1, y=1, direction="S"):
        self.space = space 
        self.position = (x, y)
        if direction in self.directions:
            self.direction = direction
        else:
            raise ValueError("Direction must be one of 'N', 'E', 'S', or 'W'")

    def turnRight(self):
        self.direction = self.directions[(self.directions.index(self.direction)+1) % len(self.directions)]

    def turnLeft(self):
        self.direction = self.directions[(self.directions.index(self.direction)-1) % len(self.directions)]

    def move(self, steps=1):
        dx, dy = self.directions[self.direction]
        new_pos = self.position + (dx * steps, dy * steps)

        if self.space.isValidPosition(new_pos[1], new_pos[0]) and not self.space.isOccupied(new_pos[1], new_pos[0]):
            self.position = new_pos
        else:
            print("Move blocked: either out of bounds or space is occupied.")


        