# arrays

single-dimension c++ arrays, fixed size, 0-based indexing, initialization, reading and printing with loops, passing arrays to functions, duplicate checking, and returning multiple outputs through an array parameter. all code uses `using namespace std;`.

---

## array basics

an array stores multiple values of the **same type** in contiguous memory with a **fixed size** known at compile time.

- every element has the same type (all `int`, or all `double`, etc.).
- the size cannot grow or shrink after declaration.
- indexes start at `0` and end at `size - 1`.

```text
int a[5] = {10, 20, 30, 40, 50};

index:   0    1    2    3    4
value:  10   20   30   40   50
```

### declaration and initialization

```cpp
const int SIZE = 5;
int numbers[SIZE];                    // 5 uninitialized ints (garbage values)
int scores[4] = {80, 95, 70, 65};     // 4 elements initialized
int zeros[5] = {0};                   // all 5 elements set to 0
```

### reading and printing with loops

```cpp
#include <iostream>
using namespace std;

int main() {
    const int SIZE = 5;
    int numbers[SIZE];

    for (int i = 0; i < SIZE; i++) {
        cout << "enter element " << i + 1 << ": ";
        cin >> numbers[i];
    }

    for (int i = 0; i < SIZE; i++) {
        cout << numbers[i] << " ";
    }
    cout << endl;

    // finding min and max: start both at the first element
    int maxVal = numbers[0];
    int minVal = numbers[0];
    for (int i = 1; i < SIZE; i++) {
        if (numbers[i] > maxVal) maxVal = numbers[i];
        if (numbers[i] < minVal) minVal = numbers[i];
    }
    cout << "min: " << minVal << ", max: " << maxVal << endl;
    return 0;
}
```

### problem 1: single-dimension array traversal

```cpp
#include <iostream>
using namespace std;

int main() {
    int a[5] = {10, 20, 30, 40, 50};

    for (int i = 0; i <= 4; i++) {
        cout << "element " << i << " = " << a[i] << endl;
    }
    return 0;
}
```

### problem 2: bar chart (histogram) from an array

for each element `a[i]`, print `a[i]` copies of a character chosen by the user using a nested loop.

```cpp
#include <iostream>
using namespace std;

int main() {
    int a[5] = {10, 20, 30, 40, 50};
    char ch;

    cout << "enter a single character" << endl;
    cin >> ch;

    for (int i = 0; i < 5; i++) {
        cout << i << "\t" << a[i] << "\t";
        for (int j = 1; j <= a[i]; j++) {
            cout << ch;
        }
        cout << endl;
    }
    return 0;
}
```

### problem 3: weekly product sales

```cpp
#include <iostream>
using namespace std;

int main() {
    const int DAYS = 7;
    int productAmounts[DAYS];
    int sum = 0;

    cout << "enter the product amounts one by one for one week:" << endl;
    for (int i = 0; i < DAYS; i++) {
        cin >> productAmounts[i];
        sum = sum + productAmounts[i];
    }

    cout << "**** here is the list of the situation ****" << endl;
    for (int i = 0; i < DAYS; i++) {
        cout << "day " << i + 1 << ": " << productAmounts[i] << endl;
    }
    cout << "the total amount is " << sum << endl;
    return 0;
}
```

---

## passing arrays to functions

when you pass an array to a function:

- write `int a[]` in the parameter list, and always pass the **size** as a second parameter (`int len`), because the function doesn't know how long the array is.
- when calling the function, pass only the **array name** (`myArray`), **not** `myArray[5]`.
- arrays are passed by address (not copied), so changes made to `a[i]` inside a function directly modify the original array in `main()`.

### problem 4: fill, print, and sum with modular functions

```cpp
#include <iostream>
using namespace std;

void fillMyArray(int a[], int len) {
    cout << "let's enter " << len << " numbers from the keyboard" << endl;
    for (int i = 0; i < len; i++) {
        cin >> a[i];
    }
}

void printMyArray(int a[], int len) {
    cout << "here is the list of your elements" << endl;
    for (int i = 0; i < len; i++) {
        cout << a[i] << " ";
    }
    cout << endl;
}

int getSumOfElements(int a[], int len) {
    int sum = 0;
    for (int i = 0; i < len; i++) {
        sum = sum + a[i];
    }
    return sum;
}

int main() {
    const int SIZE = 5;
    int myArray[SIZE];

    fillMyArray(myArray, SIZE);
    printMyArray(myArray, SIZE);
    cout << "the sum of the elements is " << getSumOfElements(myArray, SIZE) << endl;
    return 0;
}
```

### problem 5: weekly sales analysis with functions

counts how many days had sales strictly above the weekly average by combining three helper functions.

```cpp
#include <iostream>
using namespace std;

void fillAndPrint(int products[], int size) {
    cout << "enter the product amounts one by one for one week:" << endl;
    for (int i = 0; i < size; i++) {
        cout << "enter day " << (i + 1) << " amount: ";
        cin >> products[i];
    }

    cout << "**** here is the list of the situation ****" << endl;
    for (int i = 0; i < size; i++) {
        cout << products[i] << endl;
    }
}

int getTheTotalSalesAmount(int products[], int size) {
    int sum = 0;
    for (int i = 0; i < size; i++) {
        sum = sum + products[i];
    }
    return sum;
}

int checkMoreThanAverage(int myArray[], int len) {
    double average = (double)getTheTotalSalesAmount(myArray, len) / len;
    int counter = 0;
    for (int i = 0; i < len; i++) {
        if (myArray[i] > average) {
            counter++;
        }
    }
    return counter;
}

int main() {
    const int ARRAY_SIZE = 7;
    int myArray[ARRAY_SIZE];

    // pass myArray, NOT myArray[7]
    fillAndPrint(myArray, ARRAY_SIZE);
    cout << "the total sales amount is " << getTheTotalSalesAmount(myArray, ARRAY_SIZE) << endl;
    cout << "there are " << checkMoreThanAverage(myArray, ARRAY_SIZE)
         << " days with sales above average" << endl;
    return 0;
}
```

### problem 6: preventing duplicate entries in an array

before keeping a newly entered value `temp`, scan all previously filled positions `0 .. i - 1`. if `temp` is already there, set `isFound = true`, decrement `i--` so the same slot is asked again, and `break`.

```cpp
#include <iostream>
using namespace std;

int main() {
    const int SIZE = 5;
    int a[SIZE] = {0};
    int temp;

    for (int i = 0; i < SIZE; i++) {
        cout << "enter element " << (i + 1) << " of the array = ";
        cin >> temp;

        bool isFound = false;
        for (int j = 0; j < i; j++) {
            if (a[j] == temp) { // double == for comparison, not =
                isFound = true;
                break;
            }
        }

        if (!isFound) {
            a[i] = temp;
        } else {
            cout << "you have entered " << temp << " before." << endl;
            i--; // retry this index
        }
    }

    for (int i = 0; i < SIZE; i++) {
        cout << a[i] << " ";
    }
    cout << endl;
    return 0;
}
```

### problem 7: quadratic equation solver using input & output arrays

a c++ function can only `return` one value, so here we return the **number of real roots** (`0`, `1`, or `2`) and write the actual roots into the `roots[]` output array.

```cpp
#include <iostream>
#include <cmath>
using namespace std;

int solveQuadratics(double coefficients[], double roots[]) {
    double a = coefficients[0];
    double b = coefficients[1];
    double c = coefficients[2];

    double delta = b * b - 4 * a * c;
    if (delta < 0) {
        return 0;
    } else if (delta == 0) {
        roots[0] = -b / (2 * a);
        roots[1] = -b / (2 * a);
        return 1;
    } else {
        roots[0] = (-b + sqrt(delta)) / (2 * a);
        roots[1] = (-b - sqrt(delta)) / (2 * a);
        return 2;
    }
}

int main() {
    const int COEFF_SIZE = 3;
    const int ROOTS_SIZE = 2;
    double eqn[COEFF_SIZE];
    double roots[ROOTS_SIZE];

    cout << "enter coefficients a, b, c: ";
    for (int i = 0; i < COEFF_SIZE; i++) {
        cin >> eqn[i];
    }

    int numberOfRoots = solveQuadratics(eqn, roots);
    if (numberOfRoots == 0) {
        cout << "there are no real roots" << endl;
    } else if (numberOfRoots == 1) {
        cout << "there are two equal roots (one unique root)" << endl;
        cout << "x1 = " << roots[0] << endl;
        cout << "x2 = " << roots[1] << endl;
    } else {
        cout << "there are two different roots" << endl;
        cout << "x1 = " << roots[0] << endl;
        cout << "x2 = " << roots[1] << endl;
    }
    return 0;
}
```

---

## common mistakes

- **off-by-one bounds:** for an array of size `N`, valid indexes are `0` to `N - 1`. looping `i <= N` reads/writes past the end of the array (undefined behavior).
- **passing `myArray[7]` instead of `myArray`:** `myArray[7]` is a single out-of-bounds `int`, not the array. pass the array name `myArray` along with its size.
- **assignment instead of comparison:** writing `if (a[j] = temp)` overwrites `a[j]` instead of comparing; always use `==`.
- **forgetting `sum = sum + productAmounts[i]`:** writing `sum = sum + productAmounts` adds a memory address instead of the element value.
