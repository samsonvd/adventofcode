from utils import input_file, print_results
import re


def set_bit(v: int, index: int, x: bool | int) -> int:
    """Set the index:th bit of v to 1 if x is truthy, else to 0, and return the new value."""
    mask = 1 << index  # Compute mask, an integer with just bit 'index' set.
    v &= ~mask  # Clear the bit indicated by the mask (if x is False)
    if x:
        v |= mask  # If x was True, set the bit indicated by the mask.
    return v  # Return the result, we're done.

def parse_line(line: str) -> tuple[int, list[int], set[int]]:
    goal_str, *button_strs, joltage_str = line.strip().split()

    goal = 0
    for ci, c in enumerate(goal_str[1:-1]):
        if c == "#":
            goal |= 1 << ci
    
    buttons = [tuple(map(int, re.findall(r"\d+", button))) for button in buttons],



with input_file(10) as f:
    lines = [line.strip().split() for line in f.readlines()]
    machines = [
        (
            tuple(c == "#" for c in goal[1:-1]),
            [tuple(map(int, re.findall(r"\d+", button))) for button in buttons],
            set(map(int, re.findall(r"\d+", joltages))),
        )
        for goal, *buttons, joltages in lines
    ]


def solve_p1(machine: tuple[tuple[bool, ...], list[tuple[int, ...], set[int]]]) -> int:
    goal, buttons, _ = machine
    
    lights = [False for _ in range(len(goal))]
    seen = set()
    while lights != goal:



print(machines)
