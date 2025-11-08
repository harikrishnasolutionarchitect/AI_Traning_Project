#!/usr/bin/env python3
"""Small interactive calculator that:
- accepts two numbers (int/float, supports big ints)
- supports operations: +, -, *, /, %, ** (and some word forms)
- prints result and optionally saves to C:\Downloads (txt + history CSV)

This file is non-destructive: original files are not overwritten.
"""

import os
from datetime import datetime
from typing import Union

Number = Union[int, float]
DOWNLOADS = r"C:\Downloads"


def parse_number(s: str) -> Number:
    s = s.strip()
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            raise ValueError(f"Invalid number: {s!r}")


def calculate(a: Number, b: Number, op: str) -> Number:
    op = op.strip().lower()
    if op in ("+", "add", "plus"):
        return a + b
    if op in ("-", "sub", "subtract", "minus"):
        return a - b
    if op in ("*", "mul", "multiply", "times"):
        return a * b
    if op in ("/", "div", "divide"):
        if b == 0:
            raise ZeroDivisionError("Division by zero")
        return a / b
    if op in ("%", "mod", "modulus"):
        if b == 0:
            raise ZeroDivisionError("Modulo by zero")
        return a % b
    if op in ("**", "pow", "power"):
        return a ** b
    raise ValueError(f"Unsupported operation: {op!r}")


def save_results(a: Number, b: Number, op: str, result: Number) -> tuple[str, str]:
    os.makedirs(DOWNLOADS, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    txt_path = os.path.join(DOWNLOADS, f"calculation_{ts}.txt")
    csv_path = os.path.join(DOWNLOADS, "calculation_history.csv")
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(f"{a} {op} {b} = {result}\n")
        f.write(f"timestamp: {datetime.now().isoformat(sep=' ')}\n")
    header_needed = not os.path.exists(csv_path)
    with open(csv_path, "a", encoding="utf-8") as f:
        if header_needed:
            f.write("timestamp,a,op,b,result\n")
        f.write(f"{datetime.now().isoformat(sep=' ')},{a},{op},{b},{result}\n")
    return txt_path, csv_path


def main() -> None:
    print("Simple calculator (supports +, -, *, /, %, **)" )
    while True:
        try:
            a = parse_number(input("Enter first number: "))
            break
        except ValueError as e:
            print(e)
    while True:
        try:
            b = parse_number(input("Enter second number: "))
            break
        except ValueError as e:
            print(e)
    op = input("Operation (+, -, *, /, %, **) or word (add, sub, mul): ").strip().lower()
    try:
        result = calculate(a, b, op)
    except Exception as e:
        print("Error:", e)
        return
    print(f"Result: {a} {op} {b} = {result}")
    if input("Save result to C:\\Downloads? (y/N): ").strip().lower() == "y":
        try:
            txt, csv = save_results(a, b, op, result)
            print("Saved:", txt)
            print("History appended:", csv)
        except Exception as e:
            print("Failed to save:", e)


if __name__ == "__main__":
    main()
