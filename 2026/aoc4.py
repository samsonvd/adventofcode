from types import NoneType
from typing import Generator

from utils import input_file, print_results

with input_file(4) as f:
    barcodes = f.read().splitlines()

def gen_substrs(s: str, l: int) -> Generator[str]:
    i = 0
    while i < len(s):
        subs = s[i:i+l]
        rem = l - len(subs)
        subs += "?" * rem
        yield subs
        i += l


def valid_at_length(barcode: str, l: int):
    def valid_set(s: set) -> bool:
        return len(s) == 1 or (
            len(s) == 2 and "?" in s
        )

    return all(valid_set(s) for s in map(frozenset, zip(*gen_substrs(barcode, l))))

def find_minimum_instructions(barcode: str) -> int | NoneType:
    for l in range(1, len(barcode) + 1):
        if valid_at_length(barcode, l):
            return l
    return None

p1 = 0

for barcode in barcodes:
    p1 += find_minimum_instructions(barcode)

p2 = find_minimum_instructions("".join(barcodes))

print_results(p1, p2)