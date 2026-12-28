names = []
with open("names.txt", encoding="utf-8") as file:
    for line in file:
        names.append(line.rstrip())
for name in sorted(names):
    print("hello,",name)
for name in sorted(names,reverse = True):
    print("hello,",name)