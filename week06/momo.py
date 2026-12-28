import sys

if len(sys.argv) != 2:
    sys.exit("Usage:python momo.py amount(50)")
else:
    try:
        float(sys.argv[1])
    except ValueError:
        sys.exit(f"Not a number: {sys.argv[1]}")

file = open("amount.txt","a",encoding = "utf-8")
file.write(f"{sys.argv[1]}\n")
file.close()