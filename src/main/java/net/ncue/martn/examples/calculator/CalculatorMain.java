package net.ncue.martn.examples.calculator;

import java.util.Scanner;

public class CalculatorMain {

    public static void main(String[] args) {
        Calculator calculator = new Calculator();
        Scanner scanner = new Scanner(System.in);

        System.out.println("=== 계산기 프로그램 ===");
        System.out.println("사용 가능한 연산:");
        System.out.println("1. 덧셈 (+)");
        System.out.println("2. 뺄셈 (-)");
        System.out.println("3. 곱셈 (*)");
        System.out.println("4. 나눗셈 (/)");
        System.out.println("5. 거듭제곱 (^)");
        System.out.println("6. 제곱근 (√)");
        System.out.println("7. 나머지 (%)");
        System.out.println("0. 종료");

        while (true) {
            System.out.print("\n연산을 선택하세요 (0-7): ");
            int choice = scanner.nextInt();

            if (choice == 0) {
                System.out.println("계산기를 종료합니다.");
                break;
            }

            try {
                double result = 0;

                if (choice == 6) {
                    System.out.print("숫자를 입력하세요: ");
                    double num = scanner.nextDouble();
                    result = calculator.squareRoot(num);
                } else if (choice >= 1 && choice <= 7) {
                    System.out.print("첫 번째 숫자를 입력하세요: ");
                    double num1 = scanner.nextDouble();
                    System.out.print("두 번째 숫자를 입력하세요: ");
                    double num2 = scanner.nextDouble();

                    switch (choice) {
                        case 1:
                            result = calculator.add(num1, num2);
                            break;
                        case 2:
                            result = calculator.subtract(num1, num2);
                            break;
                        case 3:
                            result = calculator.multiply(num1, num2);
                            break;
                        case 4:
                            result = calculator.divide(num1, num2);
                            break;
                        case 5:
                            result = calculator.power(num1, num2);
                            break;
                        case 7:
                            result = calculator.modulo(num1, num2);
                            break;
                    }
                } else {
                    System.out.println("잘못된 선택입니다. 0-7 사이의 숫자를 입력하세요.");
                    continue;
                }

                System.out.println("결과: " + result);

            } catch (ArithmeticException e) {
                System.out.println("오류: " + e.getMessage());
            } catch (Exception e) {
                System.out.println("입력 오류가 발생했습니다.");
                scanner.nextLine();
            }
        }

        scanner.close();
    }
}
