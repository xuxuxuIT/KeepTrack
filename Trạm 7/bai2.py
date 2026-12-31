def score_summary(*scores):
    return max(scores),min(scores), sum(scores)/ len(scores)

print(score_summary(7,9,8))
print(score_summary(6,10,8,7,9))