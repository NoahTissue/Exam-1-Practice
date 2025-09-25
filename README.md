# Python Practice Functions for Exam 1

A collection of simple Python functions covering loops, conditionals, and console output, created as study material for an introductory programming course.

-----

## Functions

### `min_terms(n)`

Calculates the minimum number of terms of the series $$\frac{c^c}{2c}$$ needed for the sum to exceed `n`.

**Usage:**

```python
min_terms(50)
# Output: 4
```

### `fixxbuxx(max)`

A "FizzBuzz" variant. Iterates up to `max`, printing 'fizz' for multiples of 3, 'buzz' for multiples of 5, and 'fizzbuzz' for multiples of both.

**Usage:**

```python
fixxbuxx(7)
# Output:
# fizzbuzz
# 1
# 2
# fizz
# 4
# buzz
# fizz
# 7
```

### `print_square(side_length)`

Prints a hollow square of asterisks (`*`) of a given side length.

**Usage:**

```python
print_square(5)
# Output:
# *****
# * *
# * *
# * *
# *****
```

### `print_pyramid(height)`

Prints an inverted pyramid of asterisks, starting with a top row of `height` asterisks.

**Usage:**

```python
print_pyramid(5)
# Output:
# * * * * *
#  * * * *
#   * * *
#    * *
#     *
```
