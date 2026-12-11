
class Person:
    def __init__(self, fname: str, lname: str):
        self.fname = fname
        self.lname = lname
    
    def name(self):
        return (self.fname, self.lname)

class Wizard(Person):
    def __init__(self, robe_colour: str, fname: str, lname: str):
        super().__init__(fname, lname)
        self.__robe_colour = robe_colour
    
    def dragonball(self) -> None:
        return "Poof!"