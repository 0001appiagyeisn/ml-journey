import sys
from stats import mean,median,std_dev,mode 


if len(sys.argv) < 2:
    sys.exit("Usage: python momo_cli.py 2331 ...")
else:
    
    try:
        sales = []
        for sale in sys.argv[1:]:
            sales.append(float(sale))

        biggest = 0

        for num in sales:
            if num > biggest:
                biggest = num
        
        print(f"Days:    {len(sales)}")
        print(f"Total:   GH₵ {sum(sales):,.2f}")
        print(f"Mean:    GH₵ {mean(sales):,.2f}")
        print(f"Median:  GH₵ {median(sales):,.2f}")
        print(f"SD:      GH₵ {std_dev(sales):,.2f}")
        print(f"Biggest: GH₵ {biggest:,.2f}")

        z = ((max(sales) - mean(sales))/std_dev(sales))
        if z > 2 or z < -2:
            print(f"Z = {z:.2f} (unusual)")
        else:
            print(f"Z = {z:.2f}")
    except ValueError:
        sys.exit(f"{sale} is not a number...try numbers like 56 ")


