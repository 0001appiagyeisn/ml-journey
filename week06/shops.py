import csv
import sys

shops = []
with open("shops.csv", encoding = "utf-8") as file:
    reader = csv.reader(file)
    for name,place in reader:
        shops.append({"name":name,"place":place})

if not shops:
    sys.exit("The shop list is empty")

for shop in sorted(shops, key = lambda n: n['name']):
    print(f"{shop['name']} is at {shop['place']}")