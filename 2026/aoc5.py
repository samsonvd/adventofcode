from collections import deque
from collections.abc import Callable

from utils import input_file, print_results

with input_file(5) as f:
    inp = f.read().strip()

buttons = [b[1:-1] for b in inp.split()]

def button_fun(text: str) -> Callable[int, int]:
    if text == "oct":
        return lambda v: int(format(v, "o"))
    elif text == "bksp":
        return lambda v: v // 10
    elif "->" in text:
        return lambda v: int(str(v).replace(text[0], text[-1]))
    elif text[0] == "*":
        return lambda v: v * int(text[1:])
    elif text[0] == "/":
        return lambda v: v // int(text[1:])
    else:
        val = int(text)  # this will error for anything invalid
        return lambda v: val if v == 0 else v * 10 + val

button_funs = {
    b: button_fun(b)
    for b in buttons
}

def score_presses(buttons: tuple[str]) -> int:
    current = 0
    for button in buttons:
        current = button_funs[button](current)
    return current

def search(max_depth: int | None):
    q = deque()
    q.extend([(b, 1, tuple()) for b in buttons])
    seen = set()

    while q:
        button, depth, prev = q.popleft()
        if max_depth and depth > max_depth:
            break
        path = prev + (button,)
        score = score_presses(path)
        if score < 10_000 and score not in seen:  # < 4 digits
            q.extend([
                (b, depth + 1, path) for b in buttons
            ])
            seen.add(score)

    return seen

p1 = sum(search(3))
p2 = sum(search(None))

print_results(p1, p2)
