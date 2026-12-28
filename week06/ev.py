import sys
values = [10,40,60]
chances = [0.2,0.6,0.2]
expected_value = 0

if abs(sum(chances) - 1) > 0.0001:
    sys.exit("Chances must add up to 1")
for i in range(len(values)):
    expected_value += values[i] * chances[i]
    
print(f"Expected bags: {expected_value:.2f}")
print(f"Chances add to {sum(chances):.2f}")
