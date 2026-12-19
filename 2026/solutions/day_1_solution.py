

def create_key_list(file_name: str) -> list:
    freq_map = {}

    with open(file_name, mode="r") as file:
        for line in file:
            val = int(line)

            if val in freq_map:
                freq_map[val] += 1
            else:
                freq_map[val] = 0

    sorted_freq = dict[int, int](sorted(freq_map.items(), key=lambda freq: freq[1]))
    key_list = list[int](sorted_freq)

    return key_list


def solve_part_1(key_list: list[int]) -> int:
    result = key_list[-1] * key_list[-2] * key_list[-3]

    return result


def solve_part_2(key_list: list[int]) -> int:
    result = key_list[0] * key_list[1] * key_list[2]

    return result


if __name__ == '__main__':
    input_file = "input/day_1_input.txt"
    input_key_list = create_key_list(input_file)

    print("Part 1 solution:", solve_part_1(input_key_list))
    print("Part 2 solution:", solve_part_2(input_key_list))
    