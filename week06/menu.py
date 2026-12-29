import sys

menu = []
with open("menu.csv",encoding = "utf-8") as file:
    for line in file:
        item,price = line.rstrip().split(",")
        dish = {"food":item,"price":float(price)}
        menu.append(dish)

if not menu:
    sys.exit("No menu items found")
    
cheapest = menu[0]
for dish in menu:
    if dish["price"] < cheapest["price"]:
        cheapest = dish
    print(f"{dish['food']} costs GH₵ {dish['price']:,.2f}")
print(f"Cheapest: {cheapest['food']} (GH₵ {cheapest['price']:,.2f})")