# functions

user-defined functions, parameters and arguments, return types (`int`, `double`, `char`, `bool`), `void` functions, and functions calling other functions. all code uses `using namespace std;`.

---

## why functions

if you need to compute the sum of integers from `10` to `30`, and then from `1` to `10`, writing the whole `for` loop twice makes the program long and repetitive:

```cpp
// repeating the same loop over and over gets messy fast
int sum1 = 0;
for (int i = 10; i <= 30; i++) {
    sum1 = sum1 + i;
}
cout << "the sum from 10 to 30 is " << sum1 << endl; // 420

int sum2 = 0;
for (int i = 1; i <= 10; i++) {
    sum2 = sum2 + i;
}
cout << "the sum from 1 to 10 is " << sum2 << endl; // 55
```

instead, write the logic once as a function (just like `def` in python) and call it with different inputs.

---

## anatomy of a function

```cpp
returnType functionName(parameterType param1, parameterType param2) {
    // body
    return value;
}
```

- **return type:** the type of the value sent back (`int`, `double`, `char`, `bool`, or `void` if nothing is returned).
- **parameters:** inputs the function expects in its definition.
- **arguments:** the actual values you pass when calling the function.
- **`main()`** is also a function — it is the entry point where c++ starts running. define helper functions above `main()` (or declare their prototypes above `main()`).

### problem 1: sum of consecutive numbers

```cpp
#include <iostream>
using namespace std;

int findSumOfConsecutiveNumbers(int lower, int upper) {
    int sum = 0;
    for (int i = lower; i <= upper; i++) {
        sum = sum + i;
    }
    return sum;
}

int main() {
    cout << findSumOfConsecutiveNumbers(1, 10) << endl;  // 55
    cout << findSumOfConsecutiveNumbers(10, 30) << endl; // 420
    cout << findSumOfConsecutiveNumbers(20, 30) << endl; // 275
    return 0;
}
```

### problem 2: maximum of two numbers

```cpp
#include <iostream>
using namespace std;

int getMax(int number1, int number2) {
    int maxVal;
    if (number1 > number2) {
        maxVal = number1;
    } else {
        maxVal = number2;
    }
    return maxVal;
}

int main() {
    cout << "max of 10, 20 is " << getMax(10, 20) << endl;

    int x, y;
    cin >> x >> y;
    cout << "max of " << x << ", " << y << " is " << getMax(x, y) << endl;
    return 0;
}
```

### problem 3: factorial function called in a loop

```cpp
#include <iostream>
using namespace std;

int findFactorial(int number) {
    int product = 1;
    for (int i = 1; i <= number; i++) {
        product = product * i;
    }
    return product;
}

int main() {
    cout << "5! = " << findFactorial(5) << endl;

    for (int i = 2; i <= 5; i++) {
        cout << i << "! = " << findFactorial(i) << endl;
    }
    return 0;
}
```

---

## void vs value-returning functions

- **value-returning functions** (`int`, `double`, `char`, `bool`, ...): compute a result and hand it back with `return`, so you can print it, store it in a variable, or use it in another expression.
- **`void` functions:** do not return a value (`return;` has no value, or is omitted). use `void` when the job is just to perform an action, like printing to the screen.

### problem 4: print sign of a number (`void`)

```cpp
#include <iostream>
using namespace std;

void printState(int number) {
    if (number > 0) {
        cout << "positive" << endl;
    } else if (number == 0) {
        cout << "zero" << endl;
    } else {
        cout << "negative" << endl;
    }
}

int main() {
    printState(5);  // positive
    printState(-3); // negative
    printState(0);  // zero
    return 0;
}
```

### problem 5: void function with no parameters

```cpp
#include <iostream>
using namespace std;

void sayHelloNTimes() {
    int howMany;
    cout << "how many times do you want to say hello = ";
    cin >> howMany;

    for (int i = 1; i <= howMany; i++) {
        cout << "Hello" << endl;
    }
}

int main() {
    sayHelloNTimes();
    return 0;
}
```

### problem 6: letter grade — `void` vs `char`

same logic written two ways. the `void` version prints directly; the `char` version returns the grade letter so `main()` decides what to do with it.

```cpp
#include <iostream>
using namespace std;

// prints directly, returns nothing
void printLetterGrade(double grade) {
    if (grade >= 90)
        cout << "A";
    else if (grade >= 75)
        cout << "B";
    else if (grade >= 40)
        cout << "C";
    else
        cout << "D";
}

// returns the letter as a char
char getLetterGrade(double grade) {
    if (grade >= 90) {
        return 'A';
    } else if (grade >= 75) {
        return 'B';
    } else if (grade >= 40) {
        return 'C';
    } else {
        return 'D';
    }
}

int main() {
    printLetterGrade(50);
    cout << endl;

    char letter = getLetterGrade(92);
    cout << "grade: " << letter << endl;
    return 0;
}
```

note: you cannot write `cout << printLetterGrade(50);` because a `void` function produces no value.

---

## bool functions

a function returning `bool` gives back `true` or `false` and can be used directly inside an `if` condition.

### problem 7: check even or odd

```cpp
#include <iostream>
using namespace std;

bool isEven(int number) {
    if (number % 2 == 0)
        return true;
    else
        return false;
}

int main() {
    int myNumber;
    cout << "enter a number" << endl;
    cin >> myNumber;

    if (isEven(myNumber))
        cout << myNumber << " is an even number" << endl;
    else
        cout << myNumber << " is an odd number" << endl;

    return 0;
}
```

---

## functions calling other functions

one function can call another to break a bigger formula into small reusable pieces.

### problem 8: combination $C(n, r)$

$$C(n, r) = \binom{n}{r} = \frac{n!}{(n - r)! \cdot r!}$$

```cpp
#include <iostream>
using namespace std;

int factorial(int number) {
    int prod = 1;
    for (int i = 1; i <= number; i++) {
        prod = prod * i;
    }
    return prod;
}

double combination(int n, int r) {
    return static_cast<double>(factorial(n)) / (factorial(n - r) * factorial(r));
}

int main() {
    int n, r;
    cout << "enter n and r values = ";
    cin >> n >> r;

    cout << "C(" << n << ", " << r << ") = " << combination(n, r) << endl;
    return 0;
}
```

careful with parentheses in the denominator: `factorial(n) / factorial(n - r) * factorial(r)` divides first and then multiplies by `factorial(r)`, which is wrong. always wrap the whole denominator: `factorial(n) / (factorial(n - r) * factorial(r))`.

### problem 9: sum of digits of an integer

handles negative inputs by flipping the sign first (`number = number * -1`), then peels off digits with `% 10` and `/ 10`.

```cpp
#include <iostream>
using namespace std;

int getSumOfDigits(int number) {
    if (number < 0) {
        number = number * -1;
    }

    int sum = 0;
    while (number != 0) {
        sum = sum + number % 10;
        number = number / 10;
    }
    return sum;
}

int main() {
    int number;
    cout << "enter a number" << endl;
    cin >> number;

    cout << "sum of digits = " << getSumOfDigits(number) << endl;
    return 0;
}
```

---

## common mistakes

- forgetting to initialize accumulator variables like `int prod = 1;` or `int sum = 0;` inside a function — local variables start with garbage values in c++.
- trying to `cout <<` a `void` function. call it on its own line instead: `printState(5);`.
- forgetting `return` on a path inside a non-`void` function causes undefined behavior.
- using an `int` return type for `factorial` overflows quickly (`13!` does not fit in a 32-bit `int`). use `long long` for larger inputs.
