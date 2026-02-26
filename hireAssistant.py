import random

def interview(candidate):
    # Simulate the interview process and return a score for the candidate  
    return candidate*random.random()

def hireAssistant(n):
    best = 0
    hireCount = 0
    for i in range(1, n + 1):
        score = interview(i)
        if score > best:
            best = score
            hireCount += 1
    return best, hireCount

def main():
    n = 100
    interviewCost = 100 # average cost of interviewing a candidate
    hireCost = 500 # average cost of hiring a candidate
    best_candidate, total_hired = hireAssistant(n)
    cost = n*interviewCost + total_hired*hireCost

    print(f"Best candidate score: {best_candidate}")
    print(f"Total candidates hired: {total_hired}")
    print(f"Total cost: ${cost}")

main()