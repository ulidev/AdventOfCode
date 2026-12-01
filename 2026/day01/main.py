from collections import Counter
import math


def get_input():
    with open("input.txt", "r", encoding="utf-8") as file:
        lines = file.read().splitlines()
    return lines


def part_one():
    data = get_input()
    c = Counter(data)
    top3 = c.most_common(3)
    prod = math.prod([int(el[0]) for el in top3])
    return prod


def part_two():
    data = get_input()
    c = Counter(data).most_common()
    prod = math.prod([int(el[0]) for el in c[-3:]])
    return prod


if __name__ == "__main__":
    print(f"Part one solution: {part_one()}")
    print(f"Part two solution: {part_two()}")
