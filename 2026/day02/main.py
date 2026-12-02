from collections import Counter


def get_input():
    with open("input.txt", "r", encoding="utf-8") as file:
        lines = file.read().splitlines()[0]
    return lines


def part_one():
    PROGRAM = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    data = get_input()
    c_index = 0
    for instruction in data:
        n_index = PROGRAM[instruction]
        dist = n_index - c_index % 6
        if dist <= 0:
            dist += 6
        c_index += dist
    return c_index


def part_two():
    PRIORITIES = ["v", "b", "g", "y", "o"]

    data = get_input()
    c = Counter(data)

    res = c.get("r", 0) * 6
    offset = 0
    for priority in PRIORITIES:
        offset += 1
        reps = c.get(priority)
        if reps:
            res += reps * 6 - offset
            offset = 0
    return res


if __name__ == "__main__":
    print(f"Part one solution: {part_one()}")
    print(f"Part two solution: {part_two()}")
