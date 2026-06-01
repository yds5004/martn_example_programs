#!/usr/bin/env python3
"""간단한 계산기 프로그램"""


def add(a, b):
    """덧셈"""
    return a + b


def subtract(a, b):
    """뺄셈"""
    return a - b


def multiply(a, b):
    """곱셈"""
    return a * b


def divide(a, b):
    """나눗셈"""
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다.")
    return a / b


def calculator():
    """계산기 메인 함수"""
    print("=== 간단한 계산기 ===")
    print("1. 덧셈 (+)")
    print("2. 뺄셈 (-)")
    print("3. 곱셈 (*)")
    print("4. 나눗셈 (/)")
    print("5. 종료 (q)")
    print("=" * 25)

    while True:
        choice = input("\n연산을 선택하세요 (1-5 또는 +, -, *, /, q): ").strip()

        if choice in ['5', 'q', 'Q']:
            print("계산기를 종료합니다.")
            break

        if choice not in ['1', '2', '3', '4', '+', '-', '*', '/']:
            print("올바른 연산을 선택해주세요.")
            continue

        try:
            num1 = float(input("첫 번째 숫자를 입력하세요: "))
            num2 = float(input("두 번째 숫자를 입력하세요: "))

            if choice in ['1', '+']:
                result = add(num1, num2)
                operator = "+"
            elif choice in ['2', '-']:
                result = subtract(num1, num2)
                operator = "-"
            elif choice in ['3', '*']:
                result = multiply(num1, num2)
                operator = "*"
            elif choice in ['4', '/']:
                result = divide(num1, num2)
                operator = "/"

            print(f"\n결과: {num1} {operator} {num2} = {result}")

        except ValueError as e:
            print(f"오류: {e}")
        except Exception as e:
            print(f"예상치 못한 오류가 발생했습니다: {e}")


if __name__ == "__main__":
    calculator()
