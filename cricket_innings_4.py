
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

cumulative = []

for i in range(len(overs)):
    if i == 0:
        cumulative.append(overs[0])
    else:
        cumulative.append(cumulative[i - 1] + overs[i])

print("\n--- CUMULATIVE SCORE ---")

for i in range(len(overs)):
    print("Over", i + 1, "| Runs:", overs[i],
          "| Running Total:", cumulative[i])

milestones = [50, 100, 150]
reached = []

for target in milestones:
    reached_over = "not reached"

    for i in range(len(overs)):
        if cumulative[i] >= target:
            reached_over = i + 1
            break

    reached.append(reached_over)

print("\n--- MILESTONE REPORT ---")

for i in range(len(milestones)):
    print(milestones[i], "runs first reached in over:", reached[i])
