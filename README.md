# 예제 프로그램 모음

## 계산기 프로그램

간단한 사칙연산 계산기 프로그램입니다.

### 실행 방법

```bash
python3 src/calculator.py
```

### 테스트 실행

```bash
python3 src/test_calculator.py
```

### 사용 예시

```
계산식을 입력하세요 (예: 10 + 5): 15 + 3
결과: 15.0 + 3.0 = 18.0

계산식을 입력하세요 (예: 10 + 5): 20 / 4
결과: 20.0 / 4.0 = 5.0

계산식을 입력하세요 (예: 10 + 5): q
계산기를 종료합니다.
```

### 지원 연산

- 덧셈 (+)
- 뺄셈 (-)
- 곱셈 (*)
- 나눗셈 (/)

---

## 기존 라이브러리 정보

실행에 필요한 라이브러리는 다음과 같습니다.

dependencies {
    testCompile group: 'junit', name: 'junit', version: '4.12'

    // https://mvnrepository.com/artifact/net.htmlparser.jericho/jericho-html
    compile group: 'net.htmlparser.jericho', name: 'jericho-html', version: '3.4'

    // https://mvnrepository.com/artifact/org.jsoup/jsoup
    compile group: 'org.jsoup', name: 'jsoup', version: '1.10.1'

    // https://mvnrepository.com/artifact/mysql/mysql-connector-java
    compile group: 'mysql', name: 'mysql-connector-java', version: '5.1.6'
}