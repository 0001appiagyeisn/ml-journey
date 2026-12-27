import random

positive_test = 0
positive_and_malaria = 0

for test in range(10000):
    malaria = random.randint(1,100) <= 2
    if malaria:
        positive = random.randint(1,100) <= 90
    else:
        positive = random.randint(1,100) <= 10

    if positive:
        positive_test += 1
        if malaria:
            positive_and_malaria += 1
print(f"Positives: {positive_test}")
print(f"P(Malaria | Positive) = {positive_and_malaria/positive_test:.2f}")