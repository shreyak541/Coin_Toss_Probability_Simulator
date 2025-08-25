import random

coins = int(input("Enter number of coins to toss at once: "))
trials = int(input("Enter number of trials: "))
bias = float(input("Enter probability of Heads (0 to 1, e.g. 0.5 for fair coin): "))

results = {} # dictionary for counts

for i in range(trials):
    toss = ""
    for j in range(coins):
        if random.random() < bias:
            toss += "H"
        else:
            toss += "T"
    if toss in results:
        results[toss] += 1
    else:
        results[toss] = 1

print("              Coin Toss Probability Simulator               ")
print("------------------------------------------------------------")

print("\nResults Distribution:")
for outcome in sorted(results.keys()):
    freq = results[outcome]
    prob = freq / trials
    print(f"{outcome}: {freq} ({prob:.2%})")

def prob_of_outcome(outcome, bias):
    p = 1
    for c in outcome:
        if c == "H":
            p *= bias
        else:
            p *= (1 - bias)
    return p

print("\nTheoretical Probability:")
total_outcomes = 2 ** coins
for i in range(total_outcomes):
    outcome = ""
    n = i
    for _ in range(coins):
        if n % 2 == 0:
            outcome = "H" + outcome
        else:
            outcome = "T" + outcome
        n //= 2
    print(f"{outcome}: {prob_of_outcome(outcome, bias):.2%}")
