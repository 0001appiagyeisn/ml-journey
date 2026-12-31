import math

def binomial(n,k,p):
    return math.comb(n,k) * p**k * (1-p) ** (n-k)

print(f"P(3 Sixes in 10 throws) = {binomial(10,3,1/6):.2f}")

total = 0

for k in range(11):
    binomial_prob = binomial(10,k,1/6)
    total += binomial_prob
    print(f"{k}: {binomial_prob:.3f}")
print(f"Total: {total:.3f}")