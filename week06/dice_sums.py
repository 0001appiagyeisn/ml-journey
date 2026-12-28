
dice_sum= {}
SIDES = 6
samp_space = 0
for d1 in range(1, SIDES + 1):
    for d2 in range(1, SIDES + 1):
        total = d1 + d2
        samp_space += 1
        if total in dice_sum:
            dice_sum[total] += 1
        else:
            dice_sum[total] = 1

for r_var, count in dice_sum.items():
    print(f"{r_var}: {count}/{samp_space} = {count/samp_space:.2f}")
