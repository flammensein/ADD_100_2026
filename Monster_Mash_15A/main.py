"""
-----------------------------------------------------------------------
ASSIGNMENT 15A: THE MONSTER MASH
Purpose: Demonstrate parent-child inheritance and method overriding
         using a base Monster class and specialized subclasses.
-----------------------------------------------------------------------
[ ] 1. Header Docstring included with assignment title and purpose.
[ ] 2. Define a parent class 'Monster' with an __init__ for 'name'
[ ] 3. Define a child class 'Vampire' that inherits from Monster.
[ ] 4. Define a child class 'Zombie' that inherits from Monster.
[ ] 5. Override the 'attack' method in both children with unique prints.
[ ] 6. Instantiate both monsters and call their attack methods.
-----------------------------------------------------------------------
"""


# -----------------------------------------------------------------------
# 📌 PARENT CLASS
# -----------------------------------------------------------------------
class Monster:
    # ℹ️ Base class holding shared attributes and default behavior.
    def __init__(self, name):
        # TODO: Store the monster's name on self.name
        pass

    def attack(self):
        # TODO: Print a generic fallback attack message using self.name
        pass


# -----------------------------------------------------------------------
# 📌 CHILD CLASSES
# -----------------------------------------------------------------------
class Vampire(Monster):
    # ℹ️ Specialized Monster subclass for Vampires.
    def attack(self):
        # TODO: Override attack() with a unique Vampire print (using \t indentation)
        pass


class Zombie(Monster):
    # ℹ️ Specialized Monster subclass for Zombies.
    def attack(self):
        # TODO: Override attack() with a unique Zombie print (using \t indentation)
        pass


# -----------------------------------------------------------------------
# 📌 MAIN EXECUTION
# -----------------------------------------------------------------------
def main():
    print("\n\t=== THE MONSTER MASH ===\n")

    # TODO: Instantiate a Vampire object with a name
    # TODO: Instantiate a Zombie object with a name

    # TODO: Call attack() on both monsters to show unique behaviors
    pass


main()
