import random

rounds = 100000

hits = 0
for i in range(rounds):
    sixes = 0
    for j in range(10):
        throw = random.randint(1,6)
        if throw == 6:
            sixes += 1
    if sixes == 3:
        hits += 1
print(f"{hits/rounds:.3f}")

