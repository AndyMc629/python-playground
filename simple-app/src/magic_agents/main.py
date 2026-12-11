#from simple_app.wizard._base import Wizard, Person
from simple_app import Wizard, Person

def main() -> None:
    dude = Person("Gandalf", "The Grey")
    print(dude.name())

    wizard = Wizard(
        robe_colour="white", 
        fname="Gandalf", 
        lname="The Grey"
    )
    print(wizard.dragonball())
    print("Hello from simple-app!")