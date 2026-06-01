#!/usr/bin/env python3
"""
간단한 계산기 프로그램
사칙연산(+, -, *, /)을 지원합니다.
"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다")
    return a / b


def calculate(num1, operator, num2):
    operations = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide
    }

    if operator not in operations:
        raise ValueError(f"지원하지 않는 연산자입니다: {operator}")

    return operations[operator](num1, num2)


def main():
    print("=" * 40)
    print("계산기 프로그램")
    print("=" * 40)
    print("지원 연산: +, -, *, /")
    print("종료하려면 'q'를 입력하세요")
    print("=" * 40)

    while True:
        try:
            user_input = input("\n계산식을 입력하세요 (예: 10 + 5): ").strip()

            if user_input.lower() == 'q':
                print("계산기를 종료합니다.")
                break

            parts = user_input.split()

            if len(parts) != 3:
                print("올바른 형식으로 입력하세요 (예: 10 + 5)")
                continue

            num1_str, operator, num2_str = parts

            num1 = float(num1_str)
            num2 = float(num2_str)

            result = calculate(num1, operator, num2)
            print(f"결과: {num1} {operator} {num2} = {result}")

        except ValueError as e:
            print(f"오류: {e}")
        except Exception as e:
            print(f"예상치 못한 오류가 발생했습니다: {e}")


if __name__ == "__main__":
    main()
