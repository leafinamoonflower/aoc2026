vals = dict()
file = open("input.txt", "r")
for each in file:
    each = each.strip()
    if each == '':
        continue
    if not vals.get(each):
        vals[each] = 0
    vals[each] += 1

reverse_order = False
sorted_vals = sorted(vals.items(), key=lambda item: item[1], reverse=False)

solution = int(sorted_vals[0][0]) * int(sorted_vals[1][0]) * int(sorted_vals[2][0])

print(solution)
