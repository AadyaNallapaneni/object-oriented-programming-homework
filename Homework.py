
class Robot:

    def __init__(self, name, model, ability):
        self.name = name
        self.model = model
        self.ability = ability

    def introduce(self):
        print("Hello! My name is", self.name)
        print("My model is", self.model)
        print("My special ability is", self.ability)
        print("-------------------------")

robot1 = Robot("Tom", "T-800", "Cleaning")
robot2 = Robot("Jerry", "J-900", "Cooking")

robot1.introduce()
robot2.introduce()