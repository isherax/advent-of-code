

STARTING_POS = 0
NUM_UNIQUE_WAYPOINTS = 6
COLOR_MAPPING = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}


def get_program(file_name: str) -> int:
    with open(file_name, mode="r") as file:
        for line in file:
            program = line.strip()

    return program


def solve_part_1(program: str) -> int:
    current_pos = STARTING_POS

    for instruction in program:
        val = COLOR_MAPPING[instruction]
        cycle_shift = current_pos % NUM_UNIQUE_WAYPOINTS

        if val <= cycle_shift:
            current_pos += (NUM_UNIQUE_WAYPOINTS - cycle_shift + val)
        else:
            current_pos += (val - cycle_shift)
    
    return current_pos


def solve_part_2(program: str) -> int:
    # Assuming each waypoint is represented at least once
    max_steps = 25
    instruction_freq = {}

    for instruction in program:
        if instruction in instruction_freq:
            instruction_freq[instruction] += 1
        else:
            instruction_freq[instruction] = 0

    for key in instruction_freq.keys():
        max_steps += (instruction_freq[key] * 6)

    return max_steps


if __name__ == "__main__":
    input_file = "input/day_2_input.txt"
    input_program = get_program(input_file)
    
    print("Part 1 solution:", solve_part_1(input_program))
    print("Part 2 solution:", solve_part_2(input_program))
