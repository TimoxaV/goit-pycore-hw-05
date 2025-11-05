import re
from typing import Callable


def generator_numbers(text: str):
    for num in re.findall(r'(?<=\s)(\d*\.?\d+)(?=\s)', text):
        yield float(num)

def sum_profit(text: str, generator: Callable) -> float:
    result = 0.0
    for num in generator(text):
        result += num
    return result
