
def main():
    print(f"Malaria Town: {bayes(0.05,0.9,0.1):.2f}")
    print(f"Cat Allergy: {bayes(0.01,0.8,0.1):.4f}")

def bayes(prior,sensitivity,false_pos):
    yes = prior * sensitivity + (1 - prior) * false_pos
    return prior * sensitivity / yes
    
if __name__ == "__main__":
    main()

seasons = {"dry": 0.02, "normal": 0.05, "rainy": 0.20}

def main():
    for season,prior in seasons.items():
        print(f"{season}: {prior} -> {bayes(prior,0.9,0.1):.2f}")
    
    print(f"rainy, 2 tests:  {bayes(bayes(seasons['rainy'],0.9,0.1),0.9,0.1):.2f}")


if __name__ == "__main__":
    main()