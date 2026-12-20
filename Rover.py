from Space import Space

class Rover:

    # Defines possible directions and their corresponding movement vectors
    directions = {
        "N": (-1, 0),
        "E": (0, 1),
        "S": (1, 0),
        "W": (0, -1)
    }

    def __init__(self, space: Space, pos=(0, 0), direction="S"):
        self.space = space 
        if self.space.isValidPosition(pos) and not self.space.isOccupied(pos):
            self.position = pos
            self.space.grid[pos] = 2  # Mark the rover's position on the grid
        elif not self.space.isValidPosition(pos):
            raise ValueError("Initial position is out of bounds")
        elif self.space.isOccupied(pos):
            raise ValueError("Initial position is already occupied")
        
        if direction in self.directions:
            self.direction = direction
        else:
            raise ValueError("Direction must be one of 'N', 'E', 'S', or 'W'")

    def turnRight(self):
        self.direction = "NESW"[("NESW".index(self.direction) + 1) % 4]

    def turnLeft(self):
        self.direction = "NESW"[("NESW".index(self.direction) - 1) % 4]

    def move(self, steps=1):
        dy, dx = self.directions[self.direction]
        y, x = self.position
        new_pos = (y + dy * steps, x + dx * steps)

        if self.space.isValidPosition(new_pos) and not self.space.isOccupied(new_pos):
            self.space.grid[self.position] = 0
            self.position = new_pos
            self.space.grid[self.position] = 2
        elif not self.space.isValidPosition(new_pos):
            print("Space is out of bounds.")
        elif self.space.isOccupied(new_pos):
            print("Space is occupied.")
