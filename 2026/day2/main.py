program = []
pattern = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

with open('day2/input.txt') as f:
    program = list(f.readline().strip())


# program = list("groovyyoyo")

def get_distance(program, debug=False):
    pos = 0
    for instruction in program:
        mod_pos = pos % len(pattern)
        if pattern[instruction] <= mod_pos:
            distance = len(pattern) - mod_pos + pattern[instruction]
        elif pattern[instruction] > mod_pos:
            distance = pattern[instruction] - mod_pos
        pos += distance

        if debug:
            print(f"Instruction: {instruction}")
            print(f'mod_pos: {mod_pos}, distance: {distance}')
            for i in range(pos//len(pattern)+1):
                for j in pattern.keys():
                    print(j, end='')

            print('')

            for i in range(pos):
                print(' ', end='')
            print('^')
            print(pos)
    return pos

def get_max_distance(program, debug=False):
    counts = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
    for instruction in program:
        counts[instruction] += 1

    new_program = []
    for instruction in list("rvbgyo"):
        new_program += [instruction for _ in range(counts[instruction])]

    if debug:
        print(new_program)

    return get_distance(new_program)


print(get_distance(program))
print(get_max_distance(program))