def main(part2):
    stations = "roygbv"
    input = open('input').read().split()[0]
    if part2:
        input = sorted(input, key=lambda x: 6 if x == "r" else stations.index(x), reverse=True)
    current = 0
    sum = 0
    for i in input:
        next = stations.index(i)
        sum += (next - current) % 6 or 6
        current = next
    return sum


print(main(False))
print(main(True))