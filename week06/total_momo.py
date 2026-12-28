
import sys

amounts = []
with open("amount.txt",encoding = "utf-8") as file:
    for line in file:
        text = line.rstrip()
        if text:
            amounts.append(float(text))
        else:
            print("Empty line ignored")
if not amounts:
    sys.exit("No payments found")

print(f"{len(amounts)} payments")
print(f"Total: GH₵ {sum(amounts):,.2f}")
print(f"Biggest: GH₵ {max(amounts):,.2f}")