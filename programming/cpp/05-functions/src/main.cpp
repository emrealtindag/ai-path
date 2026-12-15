#include <iostream>

int findSumOfConsecutiveNumbers(int lower, int upper) {
    int sum = 0;
    for (int i = lower; i <= upper; i++) {
        sum += i;
    }
    return sum;
}

int getMax(int a, int b) {
    return (a > b) ? a : b;
}

long long factorial(int number) {
    long long product = 1;
    for (int i = 1; i <= number; i++) {
        product *= i;
    }
    return product;
}

void printState(int number) {
    if (number > 0) {
        std::cout << number << " -> positive\n";
    } else if (number == 0) {
        std::cout << number << " -> zero\n";
    } else {
        std::cout << number << " -> negative\n";
    }
}

char getLetterGrade(double grade) {
    if (grade >= 90.0) return 'A';
    if (grade >= 75.0) return 'B';
    if (grade >= 40.0) return 'C';
    return 'D';
}

bool isEven(int number) {
    return (number % 2 == 0);
}

double combination(int n, int r) {
    return static_cast<double>(factorial(n)) / (factorial(n - r) * factorial(r));
}

int getSumOfDigits(int number) {
    if (number < 0) {
        number = -number;
    }
    int sum = 0;
    while (number != 0) {
        sum += number % 10;
        number /= 10;
    }
    return sum;
}

int main() {
    // 1. sum of consecutive numbers
    std::cout << "--- 1. sum of consecutive numbers ---\n";
    std::cout << "sum(1..10): " << findSumOfConsecutiveNumbers(1, 10) << "\n";
    std::cout << "sum(10..30): " << findSumOfConsecutiveNumbers(10, 30) << "\n";
    std::cout << "sum(20..30): " << findSumOfConsecutiveNumbers(20, 30) << "\n\n";

    // 2. max and factorial in a loop
    std::cout << "--- 2. max and factorials ---\n";
    std::cout << "max(10, 20): " << getMax(10, 20) << "\n";
    for (int i = 2; i <= 5; i++) {
        std::cout << i << "! = " << factorial(i) << "\n";
    }
    std::cout << "\n";

    // 3. void function (sign check)
    std::cout << "--- 3. void function ---\n";
    printState(5);
    printState(0);
    printState(-3);
    std::cout << "\n";

    // 4. char and bool returning functions
    std::cout << "--- 4. char and bool functions ---\n";
    std::cout << "grade 92 -> " << getLetterGrade(92.0) << "\n";
    std::cout << "grade 50 -> " << getLetterGrade(50.0) << "\n";
    std::cout << "isEven(14): " << (isEven(14) ? "true" : "false") << "\n";
    std::cout << "isEven(7): " << (isEven(7) ? "true" : "false") << "\n\n";

    // 5. function calling function: combination C(n, r)
    std::cout << "--- 5. combination C(n, r) ---\n";
    std::cout << "C(5, 2) = " << combination(5, 2) << "\n";
    std::cout << "C(10, 3) = " << combination(10, 3) << "\n\n";

    // 6. sum of digits
    std::cout << "--- 6. sum of digits ---\n";
    std::cout << "digits of 4829: " << getSumOfDigits(4829) << "\n";
    std::cout << "digits of -307: " << getSumOfDigits(-307) << "\n";

    return 0;
}
