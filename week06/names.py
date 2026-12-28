name = input("What is your name? ")
file = open("names.txt", "a", encoding="utf-8")
file.write(f"{name}\n")
file.close()