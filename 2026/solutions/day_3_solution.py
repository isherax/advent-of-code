

CHAR_MAP = {'.': 0, '#': 1}


def get_forest(file_name: str) -> list[list[int]]:
    row = 0

    with open(file_name, mode="r") as file:
        forest = []
        for line in file:
            col = 0

            for char in line.strip():
                if col == 0:
                    forest.append([])
                
                forest[row].append(CHAR_MAP[char])
                col += 1
        
            row += 1
                    
    return forest


def solve_part_1(forest):
    row = 0
    num_squares = 0

    while row < len(forest):
        col = 0

        while col < len(forest[row]):
            if forest[row][col] == 1:
                next_col = col + 1

                while next_col < len(forest[row]):
                    if forest[row][next_col] == 1:
                        side_len = next_col - col
                        next_row = row + side_len

                        if next_row < len(forest):
                            if forest[next_row][col] == 1 and forest[next_row][next_col] == 1:
                                num_squares += 1
                    
                    next_col += 1
                
            col += 1

        row += 1

    return num_squares


if __name__ == "__main__":
    input_file = "input/day_3_input.txt"
    input_forest = get_forest(input_file)

    print("Part 1 solution:", solve_part_1(input_forest))
    # print("Part 2 solution:", solve_part_2(input_key_list))
