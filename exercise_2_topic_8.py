import re
from typing import Callable, Generator

def generator_numbers(text: str) -> Generator[float, None, None]:

    pattern = r'\ \d+\.\d+|\ \d+\ '
    for match in re.findall(pattern, text):
        yield float(match)

def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:

    return sum(func(text))

if __name__ == "__main__":
    text = "The total income of an employee consists of several parts: 1000.01 " \
    "as the main income, supplemented by additional incomes of 27.45 and 324.00 dollars."

    total_income = sum_profit(text, generator_numbers)
    print(f"Total profit: {total_income}")
