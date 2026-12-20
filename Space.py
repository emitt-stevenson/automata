import numpy as np

class Space:

    spaceStates = {
        0: "Empty",
        1: "Obstacle",
        2: "Rover"
    }

    #Constructor Method -- numpy https://www.geeksforgeeks.org/numpy/numpy-zeros-python/
    def __init__(self,y=6,x=7): # had to switch x and y because numpy arrays are row major order, so the first index is the row (y) and the second index is the column (x) so annoying :(
        self.grid = np.zeros((y, x), dtype=np.int8) #data type is int8 to save memory
    
    @property # Super cool! turns method into attribute, so you can call it like space.obstacles instead of space.obstacles()
    def obstacles(self):
        return np.argwhere(self.grid == 1) # Get the indices of obstacles

    def setObstacle(self,pos):
        y, x = pos
        if self.isValidPosition(pos) == True and pos not in self.obstacles:
            self.grid[y][x] = 1
        elif self.isValidPosition(pos) == False:
            print("Obstacle is out of bounds")
        elif pos in self.obstacles:
            print("Obstacle already exists")
    
    def deleteObstacle(self,pos):
        y, x = pos
        if self.isValidPosition(pos) == True and pos in self.obstacles:
            self.grid[y][x] = 0
        elif self.isValidPosition(pos) == False:
            print("Obstacle is out of bounds")
        elif pos not in self.obstacles:
            print("Obstacle does not exist")

    # Check if a space is within bounds
    def isValidPosition(self,pos: tuple[int, int]):
        y, x = pos
        h, w = self.grid.shape
        return y in range(h) and x in range(w) # very proud of this one, I think it is very elegant and pythonic

    # Check if a space is occupied or not
    def isOccupied(self,pos):
        if self.isValidPosition(pos) == True:
           return self.grid[pos] != 0
        else:
            print("Position is out of bounds") 

    # Print Space data
    def printSpace(self):
        print("Space Data - Coordinates are in (y,x) format starting from (0,0) in the top left corner")
        print("Grid Size: ", self.grid.shape, "    Obstacles: ", self.obstacles, "    Rover: ")
        print(self.grid)

    # Display Space (More intuitive)
    def displaySpace(self):
        print("Visualized Space")
        for y in self.grid:
            for x in y:
                if x == 0:
                    print(".", end=" ")
                elif x == 2:
                    print("8", end=" ")
                else:
                    print("x", end=" ")
            print()
        
