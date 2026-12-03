def main(part1):
    grid = [list(line) for line in open("input").read().splitlines()]
    height = len(grid)
    width = len(grid[0])
    squares = 0
    for y in range(height):
        for x in range(width):
            if grid[y][x] == '#':
                subX, subY = x, y
                while subY < height:
                    while subX+1 < width:
                        subX += 1
                        dx, dy = subX - x, subY - y
                        if (grid[subY][subX] == '#' and
                                x - dy >= 0 and
                                y + dy + dx < height and
                                x + dx - dy < width and
                                grid[y + dx][x - dy] == '#' and
                                grid[y + dy + dx][x + dx - dy] == '#'):
                            squares += 1
                    subY += 1
                    subX = x
                    if part1:
                        break
    return squares

print(main(True))
print(main(False))