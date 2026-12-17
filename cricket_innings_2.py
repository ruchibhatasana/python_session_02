
overs = [8, 12, 6, 15, 10, 18, 7, 14, 9, 20,
         11, 5, 16, 13, 4, 22, 8, 17, 12, 19]

total_score = 0
high_scoring_overs = 0

for runs in overs:
    total_score += runs

    if runs >= 10:
        high_scoring_overs += 1

print("TEAM: Sabarmati Strikers")
print("Total Score:", total_score)
print("Overs with 10 or more runs:", high_scoring_overs)

print("\n--- OVER BY OVER SCORE ---")

for i in range(len(overs)):
    print("Over", i + 1, ":", overs[i])

highest = overs[0]
lowest = overs[0]

highest_over = 1
lowest_over = 1

for i in range(len(overs)):
    if overs[i] > highest:
        highest = overs[i]
        highest_over = i + 1

    if overs[i] < lowest:
        lowest = overs[i]
        lowest_over = i + 1

print("\n--- SCORE RECORD ---")
print("Highest Runs:", highest)
print("Highest Scoring Over:", highest_over)

print("Lowest Runs:", lowest)
print("Lowest Scoring Over:", lowest_over)
