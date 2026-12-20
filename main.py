from Space import Space
from Rover import Rover

space = Space()
space.setObstacle((3, 2))
space.setObstacle((1, 1))
space.deleteObstacle((1, 1))
space.setObstacle((1, 1000))
space.deleteObstacle((200, 1))
space.setObstacle((3, 2))
rover = Rover(space)
rover.move(3)
space.displaySpace()
space.printSpace()







# Ideas: ai/machine learning connection to this program have it
# analyze real life sites and then interpret them making a model
# based on this program and then have it organize itself

