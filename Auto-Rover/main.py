from Space import Space
from Rover import Rover

space = Space()
space.addObstacle(2, 3)
rover = Rover(space, 1, 1, "S")
space.addRover(rover)

rover.moveForward()
print(rover.moveForward())
space.displaySpace()
rover.turnLeft()
rover.moveForward()
print(rover.moveForward())
space.displaySpace()






# Ideas: ai/machine learning connection to this program have it
# analyze real life sites and then interpret them making a model
# based on this program and then have it organize itself

