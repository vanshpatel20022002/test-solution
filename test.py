def isSafe(levels):
    """
    A report is safe if levels are strictly increasing or strictly decreasing,
    and every adjacent difference is between 1 and 3.
    """
    diffs = [levels[i + 1] - levels[i] for i in range(len(levels) - 1)]

    increasing = all(1 <= d <= 3 for d in diffs)
    decreasing = all(-3 <= d <= -1 for d in diffs)

    return increasing or decreasing


safe_count = 0

with open("input.txt") as f:
    for line in f:
        levels = list(map(int, line.split()))
        if isSafe(levels):
            safe_count += 1

print(safe_count)