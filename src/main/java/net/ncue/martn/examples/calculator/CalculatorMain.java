package net.ncue.martn.examples.calculator;

import java.util.Scanner;

public class CalculatorMain {

    public static void main(String[] args) {
        Calculator calculator = new Calculator();
        Scanner scanner = new Scanner(System.in);

        System.out.println("=== 간단한 계산기 프로그램 ===");
        System.out.println("사용 가능한 연산: +, -, *, /, %, ^(제곱), sqrt(제곱근)");
        System.out.println("종료하려면 'exit'를 입력하세요.\n");

        while (true) {
            try {
                System.out.print("연산자를 입력하세요 (+, -, *, /, %, ^, sqrt): ");
                String operator = scanner.nextLine().trim();

                if (operator.equalsIgnoreCase("exit")) {
                    System.out.println("계산기를 종료합니다.");
                    break;
                }

                if (operator.equalsIgnoreCase("sqrt")) {
                    System.out.print("숫자를 입력하세요: ");
                    double num = Double.parseDouble(scanner.nextLine().trim());
                    double result = calculator.squareRoot(num);
                    System.out.println("결과: √" + num + " = " + result + "\n");
                    continue;
                }

                System.out.print("첫 번째 숫자를 입력하세요: ");
                double num1 = Double.parseDouble(scanner.nextLine().trim());

                System.out.print("두 번째 숫자를 입력하세요: ");
                double num2 = Double.parseDouble(scanner.nextLine().trim());

                double result;
                String expression;

                switch (operator) {
                    case "+":
                        result = calculator.add(num1, num2);
                        expression = num1 + " + " + num2;
                        break;
                    case "-":
                        result = calculator.subtract(num1, num2);
                        expression = num1 + " - " + num2;
                        break;
                    case "*":
                        result = calculator.multiply(num1, num2);
                        expression = num1 + " × " + num2;
                        break;
                    case "/":
                        result = calculator.divide(num1, num2);
                        expression = num1 + " ÷ " + num2;
                        break;
                    case "%":
                        result = calculator.modulo(num1, num2);
                        expression = num1 + " % " + num2;
                        break;
                    case "^":
                        result = calculator.power(num1, num2);
                        expression = num1 + " ^ " + num2;
                        break;
                    default:
                        System.out.println("잘못된 연산자입니다. 다시 시도하세요.\n");
                        continue;
                }

                System.out.println("결과: " + expression + " = " + result + "\n");

            } catch (NumberFormatException e) {
                System.out.println("오류: 유효한 숫자를 입력하세요.\n");
            } catch (ArithmeticException e) {
                System.out.println("오류: " + e.getMessage() + "\n");
            } catch (Exception e) {
                System.out.println("오류가 발생했습니다: " + e.getMessage() + "\n");
            }
        }

        scanner.close();
    }
}
