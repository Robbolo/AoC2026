
with open("input-01.txt", "r") as f:
    lines = [line.strip('\n') for line in f.readlines()]

    set_list = set(lines)

counts = []
for item in set_list:
    count = lines.count(item)
    counts.append((item,count))


low_counts = counts.sort(key=lambda x: x[1], reverse=False)

counts = counts[:3]

multiply = [count[0] for count in counts]

print(counts)
print(multiply)


multiplication = 1
for x in multiply:
    multiplication *= int(x)

print(multiplication)