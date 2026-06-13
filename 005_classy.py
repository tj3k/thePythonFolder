#classy
class kitty():
    def __init__(self, name, favToy):
        self.name = name
        self.favToy = favToy

    def play(self):
        print("\n" + self.name + " is playing with the " + self.favToy)

ginna = kitty('Ginna', 'Moushley')
ginna.play()

genome = kitty('Genome', 'People')
genome.play()

# moduls
# used for storing classes in :o, kinda like c++ headers

import random

numbas = [6,7,8,9,0]

random.shuffle(numbas)
print(numbas)

numb = random.choice(numbas)
print(numb)