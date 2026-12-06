
def main(part1):
    input = open('input').read()
    if not part1:
        input = [input.replace('\n','')]
    else:
        input = input.splitlines()
    sum = 0
    for line in input:
        for period in range(1, len(line)+1):
            if(is_valid_period(line,period)):
                sum += period
                break
    return sum

def is_valid_period(string, period):
    indices = {}
    for i in range(len(string)):
        if string[i] == '?':
            continue
        elif i % period not in indices:
            indices[i % period] = string[i]
        elif string[i] != indices[i % period]:
            return False
    return True

print(main(True))
print(main(False))