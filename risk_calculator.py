risk_counts = {
    "Critical": 0,
    "High": 0,
    "Medium": 0,
    "Low": 0,
}

risks = []

def get_level(score):
     if score >= 15:
          return "Critical"
     elif score >= 10:
          return "High"
     elif score >= 5:
          return "Medium"
     else :
          return "Low"
     
count = int(input("How many risks do you want to evaluate?"))
for i in range(count):
    name=input(f"Name of risk #{i + 1}:")
    likelihood = int(input("likelihood (1-5):"))
    while likelihood <1 or likelihood > 5:
            likelihood = int(input("likelihood (1-5):"))

    impact = int(input("impact (1-5): "))
    while impact <1 or impact > 5:
            impact = int(input("impact (1-5): "))

    score = (likelihood*impact)      
    level = get_level(score)
    print(f"{name} - score: {score} - level: {level}")
    risk_counts[level]+=1
    risks.append({"name":name,"likelihood":likelihood,"impact":impact,"score":score,"level":level})

risks.sort(key=lambda risk: risk["score"], reverse=True)
for risk in risks:
    print(f"{risk['name']} - score: { risk['score']} - level: {risk['level']}")
print(f"Critical: {risk_counts['Critical']}")
print(f"High: {risk_counts['High']}")
print(f"Medium: {risk_counts['Medium']}")
print(f"Low: {risk_counts['Low']}")



