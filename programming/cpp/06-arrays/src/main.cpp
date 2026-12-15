#include <cmath>
#include <iostream>

void printArray(const int a[], int len) {
    for (int i = 0; i < len; i++) {
        std::cout << a[i] << (i + 1 < len ? " " : "");
    }
    std::cout << "\n";
}

int getSumOfElements(const int a[], int len) {
    int sum = 0;
    for (int i = 0; i < len; i++) {
        sum += a[i];
    }
    return sum;
}

int countMoreThanAverage(const int a[], int len) {
    double average = static_cast<double>(getSumOfElements(a, len)) / len;
    int counter = 0;
    for (int i = 0; i < len; i++) {
        if (a[i] > average) {
            counter++;
        }
    }
    return counter;
}

int solveQuadratics(const double coefficients[], double roots[]) {
    double a = coefficients[0];
    double b = coefficients[1];
    double c = coefficients[2];

    double delta = b * b - 4.0 * a * c;
    if (delta < 0.0) {
        return 0;
    } else if (delta == 0.0) {
        roots[0] = -b / (2.0 * a);
        roots[1] = roots[0];
        return 1;
    } else {
        roots[0] = (-b + std::sqrt(delta)) / (2.0 * a);
        roots[1] = (-b - std::sqrt(delta)) / (2.0 * a);
        return 2;
    }
}

int main() {
    // 1. array initialization, min, max, sum
    std::cout << "--- 1. basic array properties ---\n";
    const int SIZE = 5;
    int scores[SIZE] = {80, 95, 70, 65, 90};
    std::cout << "scores: ";
    printArray(scores, SIZE);

    int minVal = scores[0];
    int maxVal = scores[0];
    for (int i = 1; i < SIZE; i++) {
        if (scores[i] < minVal) minVal = scores[i];
        if (scores[i] > maxVal) maxVal = scores[i];
    }
    std::cout << "sum: " << getSumOfElements(scores, SIZE)
              << ", min: " << minVal << ", max: " << maxVal << "\n\n";

    // 2. bar chart (histogram)
    std::cout << "--- 2. array bar chart ---\n";
    int bars[5] = {3, 6, 9, 12, 15};
    for (int i = 0; i < 5; i++) {
        std::cout << i << "\t" << bars[i] << "\t";
        for (int j = 0; j < bars[i]; j++) {
            std::cout << '*';
        }
        std::cout << "\n";
    }
    std::cout << "\n";

    // 3. weekly sales analysis
    std::cout << "--- 3. weekly sales analysis ---\n";
    const int DAYS = 7;
    int weeklySales[DAYS] = {120, 85, 200, 150, 95, 240, 160};
    int totalSales = getSumOfElements(weeklySales, DAYS);
    std::cout << "sales: ";
    printArray(weeklySales, DAYS);
    std::cout << "total: " << totalSales
              << ", average: " << static_cast<double>(totalSales) / DAYS
              << ", days above average: " << countMoreThanAverage(weeklySales, DAYS) << "\n\n";

    // 4. duplicate filtering demonstration
    std::cout << "--- 4. unique elements filter ---\n";
    int inputs[7] = {4, 7, 4, 2, 7, 9, 1};
    int unique[7] = {0};
    int uniqueCount = 0;
    for (int i = 0; i < 7; i++) {
        bool isFound = false;
        for (int j = 0; j < uniqueCount; j++) {
            if (unique[j] == inputs[i]) {
                isFound = true;
                break;
            }
        }
        if (!isFound) {
            unique[uniqueCount++] = inputs[i];
        }
    }
    std::cout << "unique values: ";
    printArray(unique, uniqueCount);
    std::cout << "\n";

    // 5. quadratic solver via input & output arrays
    std::cout << "--- 5. quadratic solver with arrays ---\n";
    double eq1[3] = {1.0, -5.0, 6.0}; // (x-2)(x-3) = 0 -> roots 3, 2
    double eq2[3] = {1.0, -4.0, 4.0}; // (x-2)^2 = 0 -> root 2
    double eq3[3] = {1.0, 2.0, 5.0};  // delta < 0 -> no real roots
    const double* cases[3] = {eq1, eq2, eq3};

    for (int k = 0; k < 3; k++) {
        double roots[2] = {0.0, 0.0};
        int count = solveQuadratics(cases[k], roots);
        std::cout << "case " << k + 1 << " (" << cases[k][0] << "x^2 + "
                  << cases[k][1] << "x + " << cases[k][2] << "): ";
        if (count == 0) {
            std::cout << "no real roots\n";
        } else if (count == 1) {
            std::cout << "1 unique root: x = " << roots[0] << "\n";
        } else {
            std::cout << "2 roots: x1 = " << roots[0] << ", x2 = " << roots[1] << "\n";
        }
    }

    return 0;
}
