
def main():
    print(line("jollof", 25))
    print(line("kelewele", 7.5))

def line(food, price):
    return f"{food}: GH₵ {price:.2f}"

if __name__ == "__main__":
    main()
