actions = [a.strip("[]") for a in open("input").read().split()]

def main(part1):
    print(input)
    total = set()
    if part1:
        for action in actions:
            total.update(perform1(action, 0, 0, set()))
    else:
        total = perform2()
    return sum(total)

def perform1(action, value, depth, values):
    values.add(value)
    if depth == 3:
        return values

    value = perform_action(value, action)
    for action in actions:
        values.update(perform1(action, value, depth + 1, values))
    return values


def perform2():
    stack = [0]
    visited = set()

    while stack:
        value = stack.pop()
        for action in actions:
            newValue = perform_action(value,action)
            if len(str(newValue)) <= 4 and newValue not in visited:
                stack.append(newValue)
        visited.add(value)
    return visited

def perform_action(value,action):
    if 'bksp' in action:
        value = value // 10
    elif 'oct' in action:
        value = int(oct(value)[2:])
    elif '->' in action:
        a,b = action.split('->')
        value = int(str(value).replace(a,b))
    elif '/' in action:
        value //= int(action.split('/')[1])
    elif '*' in action:
        value *= int(action.split('*')[1])
    else:
        value = int(str(value) + action)
    return value

print(main(True))
print(main(False))