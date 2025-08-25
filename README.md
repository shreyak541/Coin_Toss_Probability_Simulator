# Coin Toss Probability Simulator

This Python script simulates tossing multiple coins and calculates the **experimental results** versus the **theoretical probabilities**.

---

## What Is a Coin Toss Probability Simulator?

A coin toss probability simulator is a program that:
- Tosses one or more coins virtually.  
- Runs multiple trials to check how often each outcome (HH, HT, TH, TT, etc.) appears.  
- Compares the experimental frequency with the expected **theoretical probability**.  
- Works for both **fair** and **biased** coins.  

**Formula:**  
If probability of Heads = `p`, then  
- P(Heads) = `p`  
- P(Tails) = `1 - p`  
- Probability of an outcome (e.g., HTH) = product of each coin’s probability.  

---

## How to Run

Save the script as `coin_toss_simulator.py` and run it:

```bash
python coin_toss_simulator.py
