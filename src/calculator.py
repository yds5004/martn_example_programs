#!/usr/bin/env python3
"""
간단한 계산기 프로그램
사칙연산(+, -, *, /)을 지원합니다.
"""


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


def get_number(prompt):
    """사용자로부터 숫자 입력 받기"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("올바른 숫자를 입력해주세요.")


def main():
    """메인 함수"""
    print("=" * 40)
    print("간단한 계산기 프로그램")
    print("=" * 40)

    while True:
        print("\n사용 가능한 연산:")
        print("1. 덧셈 (+)")
        print("2. 뺄셈 (-)")
        print("3. 곱셈 (*)")
        print("4. 나눗셈 (/)")
        print("5. 종료 (q)")

        choice = input("\n연산을 선택하세요 (1-5): ").strip()

        if choice == '5' or choice.lower() == 'q':
            print("계산기를 종료합니다.")
            break

        if choice not in ['1', '2', '3', '4']:
            print("잘못된 선택입니다. 1-5 사이의 숫자를 입력하세요.")
            continue

        num1 = get_number("첫 번째 숫자를 입력하세요: ")
        num2 = get_number("두 번째 숫자를 입력하세요: ")

        try:
            if choice == '1':
                result = add(num1, num2)
                print(f"\n결과: {num1} + {num2} = {result}")
            elif choice == '2':
                result = subtract(num1, num2)
                print(f"\n결과: {num1} - {num2} = {result}")
            elif choice == '3':
                result = multiply(num1, num2)
                print(f"\n결과: {num1} * {num2} = {result}")
            elif choice == '4':
                result = divide(num1, num2)
                print(f"\n결과: {num1} / {num2} = {result}")
        except ValueError as e:
            print(f"\n오류: {e}")


if __name__ == "__main__":
    main()
