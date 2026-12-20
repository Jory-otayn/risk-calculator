# Risk Calculator

A Python program that evaluates risks based on likelihood and impact.

## How it works

- Enter how many risks you want to evaluate
- For each risk, enter its name, likelihood (1-5), and impact (1-5)
- The program calculates the score: likelihood x impact
- Risks are sorted from highest to lowest score
- A summary shows how many risks fall into each level

## Risk levels

| Score | Level |
|---|---|
| 15-25 | Critical |
| 10-14 | High |
| 5-9 | Medium |
| 1-4 | Low |

## How to run
```bash
python risk_calculator.py
```
