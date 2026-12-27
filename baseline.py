from datetime import datetime, timezone, timedelta
from pathlib import Path
questions = [('Which represents missing data here? A) 0  B) None', 'B', 'Zero counts as a mark.'), ('How many marks are valid? A) 4  B) 5', 'A', 'Skip the single None.'), ('What is the mean? A) 48  B) 60', 'B', '240 divided by 4 is 60.'), ('How many marks are at least 75? A) 2  B) 3', 'A', '80 and 90 qualify.'), ('What does len(valid) give? A) sum  B) count', 'B', 'len counts list entries.')]
score = 0
results = []
for question, key, explanation in questions:
    answer = input(question + " ").strip().upper()
    while answer not in ("A", "B"):
        answer = input("Enter A or B ").strip().upper()
    if answer == key:
        score += 1
    results.append(question + " | Your answer " + answer + " | Correct " + key + " | " + explanation)
stamp = datetime.now(timezone(timedelta(hours=5, minutes=30))).isoformat(timespec="seconds")
summary = "NVIDIA • Week 1 • " + stamp + "\nBaseline " + str(score) + "/5"
print(summary)
print(*results, sep="\n")


marks = [70, None, 80, 0, 90]
valid = []
for mark in marks:
    if mark is not None:
        valid.append(mark)
print("Valid marks", valid)
print("Count", len(valid))
print("Mean", sum(valid) / len(valid))
print("At least 75", sum(mark >= 75 for mark in valid))

reflection = input("What did you learn or need to practise? ")
log = summary + "\n" + "\n".join(results) + "\nExercise: Clean a list of marks, count valid entries and calculate a mean\nReflection: " + reflection
with Path("NVIDIA_log.txt").open("a", encoding="utf-8") as output:
    output.write(log + "\n\n")
print(log)
print("Saved NVIDIA_log.txt")