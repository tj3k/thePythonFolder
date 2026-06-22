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
# used for storing classes in :o, kinda like c++ headrz

import random

numbas = [6,7,8,9,0]

random.shuffle(numbas)
print("\n",numbas)
# print(*numbas, sep='\n') cool thing I found (spaces each entry in new line)

numb = random.choice(numbas)
print(numb)

#new stuff (dictionaries n collections)

scotlandCities =[
    'Glasgow',
    'Shetland',
    'Edinburgh',
    'Falkirk',
]
scotlandSymbols = {
    'animal': 'unicorn',
    'meal': 'tikka masala', # 'fish & chips', 'pork pie',
    'flower': 'thistle',
    #etc etc
}

print ("\n" + scotlandSymbols['meal'] + "\n")


#iterations

spices = [
    'salt',
    'pepper',
    'cumin',
    'tumeric',
]

for spice in spices:
    print(spice)

print("we're done here")

print('\n' "Now let's iterate on numbers" + '\n')
i = 5
while i <= 100:
    print(i)
    i += 5
print('\n' + "donezo")