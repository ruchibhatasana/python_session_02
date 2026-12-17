
overs = [8, 12, 6, 15, 10, 18, 7, 14, 9, 20,
         11, 5, 16, 13, 4, 22, 8, 17, 12, 19]

total_score = 0
high_scoring_overs = 0

for runs in overs:
    total_score += runs

    if runs >= 10:
        high_scoring_overs += 1

print("TEAM: Sabarmati Strikers")
print("Total Overs:", len(overs))
print("Total Score:", total_score)
print("Overs with 10 or more runs:", high_scoring_overs)
