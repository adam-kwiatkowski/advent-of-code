import os


input_path = os.path.join(os.path.dirname(__file__), 'input.txt')

if __name__ == '__main__':
    current_position = 50
    landed_on_zero = 0 
    passed_zero = 0

    with open(input_path, 'r') as file:
        for line in file.readlines():
            clicks = int(line[1:])

            if line[0] == 'R':
                passed_zero += (current_position + clicks) // 100
                current_position = (current_position + clicks) % 100
            elif line[0] == 'L':
                if clicks > current_position:
                    passed_zero += (clicks - current_position + 99) // 100
                current_position = (current_position - clicks) % 100

            if current_position == 0:
                landed_on_zero += 1

            print(f'The dial is rotated {"R" if line[0] == "R" else "L"}{clicks} to point at {current_position}')
            # print(f'The dial is rotated {"R" if line[0] == "R" else "L"}{clicks} to point at {current_position}{f", and passed 0: {full_rotations} time{'s' if full_rotations > 1 else ''}" if full_rotations > 0 else ""}')

    print(f"Landed on 0: {landed_on_zero} times")
    print(f"Passed 0: {passed_zero} times")
    print(f"Sum: {landed_on_zero + passed_zero}")
