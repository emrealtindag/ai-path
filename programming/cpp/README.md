# modern c++

c++ notes, starting from the basics we cover in class and going towards memory, data structures and systems programming.

---

## modules

all code uses `using namespace std;`, the same way we write it in class.

1. **[01-variables-data-types-operators](./01-variables-data-types-operators/)**: first program, comments, `endl` vs `\n`, escape characters, data types, integer division and casting, `%`, `<cmath>`, `const`, `setprecision` and `fixed`, compound operators, `++` / `--`.
2. **[02-conditions](./02-conditions/)**: comparisons, `boolalpha`, `&&` `||` `^` `!` and truth tables, if / else if / else, `rand` and `srand`, `switch` and fall-through, ascii codes, `<cctype>`, the ternary operator.
3. **[03-loops](./03-loops/)**: `while`, `do-while`, `for`, tracing loops, counters and sums, series, prime numbers, timed quiz (`time_t`/`difftime`), integer reversal, nested loops and triangle patterns, `break` / `continue`.
4. **[04-strings](./04-strings/)**: `char` vs `string`, indexes, `length()`, looping over a string, `getline` and `cin.ignore()`, two-index palindrome check.
5. **[05-functions](./05-functions/)**: user-defined functions, parameters and arguments, return types (`int`, `double`, `char`, `bool`), `void` vs value-returning functions, functions calling functions (`combination`), digit sum.
6. **[06-arrays](./06-arrays/)**: single-dimension fixed-size arrays, 0-based indexing, initialization, loop traversal, histograms, passing arrays to functions, duplicate checking, quadratic solver with output arrays.

---

## next modules

- `07-pointers-and-references`
- `08-structs-and-classes`
- `09-smart-pointers-and-raii`
- `10-stl-containers-and-algorithms`
