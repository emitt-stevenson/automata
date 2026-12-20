import numpy as np

class Space:

    spaceStates = {
        0: "Empty",
        1: "Obstacle",
        2: "Rover"
    }

    #Constructor Method
    def __init__(self,x=7,y=6):
        self.grid = np.zeros((x, y), dtype=int)
        

    def addObstacle(self,row,col):
        if row in range(1, self.rows+1) and col in range(1, self.cols+1):
            self.grid[row-1][col-1] = 1
        else:
            print("Obstacle is out of bounds")

    def removeObstacle(self,row,col):
        if row in range(1, self.rows+1) and col in range(1, self.cols+1):
            self.grid[row-1][col-1] = 0
        else:
            print("Obstacle is out of bounds")

    # Check if a space is within bounds
    def isValidPosition(self,row,col):
        return row in range(1, self.rows+1) and col in range(1, self.cols+1)
    
    # Check if a space is occupied or not
    def isOccupied(self,row,col):
        if self.isValidPosition(row,col) == True:
           return self.grid[row-1][col-1] == 1
        else:
            print("Position is out of bounds")

    # Add a rover to the space
    def addRover(self,rover):
        row = rover.y
        col = rover.x
        if self.isValidPosition(row,col) == True:
            if self.grid[row-1][col-1] == 0:
                self.grid[row-1][col-1] = 2
            else:
                print("Cannot add rover, space is occupied")    

    # Print Space data
    def printSpace(self):
        for rows in self.grid:
            print(rows)

    # Display Space (More intuitive)
    def displaySpace(self):
        print("Visualized Space")
        for rows in self.grid:
            for cols in rows:
                if cols == 0:
                    print(".", end=" ")
                elif cols == 2:
                    print("8", end=" ")
                else:
                    print("x", end=" ")
            print()
        
