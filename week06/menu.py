import sys

menu = []
with open("menu.csv",encoding = "utf-8") as file:
    for line in file:
        food,price = line.rstrip().split(",")
        menu.append({"food":food,"price":float(price)})

if not menu:
    sys.exit("The menu is empty")

cheapest = menu[0]
for item in sorted(menu, key = lambda dish :dish["price"]):
    if item["price"] < cheapest["price"]:
        cheapest = item
    print(f"{item['food']} costs GH₵ {item['price']}")
print(f"Cheapest: {cheapest['food']} (GH₵ {cheapest['price']})")