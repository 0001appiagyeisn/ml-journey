

def main():
    print(f"Malaria Town: {bayes(0.05,0.9,0.1):.2f}")
    print(f"Cat Allergy: {bayes(0.01,0.8,0.1):.4f}")

def bayes(prior,sensitivity,false_pos):
    yes = prior * sensitivity + (1 - prior) * false_pos
    return prior * sensitivity / yes
    
if __name__ == "__main__":
    main()