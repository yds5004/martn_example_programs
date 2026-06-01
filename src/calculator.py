#!/usr/bin/env python3
"""
간단한 계산기 프로그램
덧셈, 뺄셈, 곱셈, 나눗셈을 지원합니다.
"""


def add(a, b):
    """두 수의 합을 반환합니다."""
    return a + b


def subtract(a, b):
    """두 수의 차를 반환합니다."""
    return a - b


def multiply(a, b):
    """두 수의 곱을 반환합니다."""
    return a * b


def divide(a, b):
    """두 수의 나눗셈을 반환합니다."""
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다.")
    return a / b


def main():
    """계산기 메인 함수"""
    print("=" * 40)
    print("간단한 계산기 프로그램")
    print("=" * 40)

    while True:
        print("\n연산을 선택하세요:")
        print("1. 덧셈 (+)")
        print("2. 뺄셈 (-)")
        print("3. 곱셈 (*)")
        print("4. 나눗셈 (/)")
        print("5. 종료")

        choice = input("\n선택 (1-5): ").strip()

        if choice == '5':
            print("계산기를 종료합니다.")
            break

        if choice not in ['1', '2', '3', '4']:
            print("잘못된 선택입니다. 1-5 사이의 숫자를 입력하세요.")
            continue

        try:
            num1 = float(input("첫 번째 숫자를 입력하세요: "))
            num2 = float(input("두 번째 숫자를 입력하세요: "))

            if choice == '1':
                result = add(num1, num2)
                operator = '+'
            elif choice == '2':
                result = subtract(num1, num2)
                operator = '-'
            elif choice == '3':
                result = multiply(num1, num2)
                operator = '*'
            else:
                result = divide(num1, num2)
                operator = '/'

            print(f"\n결과: {num1} {operator} {num2} = {result}")

        except ValueError as e:
            print(f"\n오류: {e}")
        except Exception as e:
            print(f"\n예상치 못한 오류가 발생했습니다: {e}")


if __name__ == "__main__":
    main()
