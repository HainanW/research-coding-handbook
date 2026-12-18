# 08-01 — Example 1: Attributes, calls, and printing

<!-- print:omit -->
[Back to the handbook](../README.md) · [Chapter 08](08-main-python-classes.md) · [English–Chinese edition](<08-01-Example 1 - Attributes and calls.zh-CN.md>) · [Bilingual PDF](<print/08-01-Example 1 - Attributes and calls.zh-CN.pdf>)
<!-- /print:omit -->

## 1. Three operations to separate

**An object can store data and provide operations.** Start with a familiar list:

```python
numbers = [10, 20]
numbers.append(30)
print(numbers)  # [10, 20, 30]
```

`numbers` is an object: a particular list. `append` is an operation that the list provides. `numbers.append(30)` means “add `30` to this list.” A function used as an object's operation is called a **method**.

In the next example, `r.value` reads stored data, while `r.doubled()` performs a calculation. Focus on **reading data versus calling an operation** first.

| Expression | What it does |
| --- | --- |
| `r.value` | Reads the attribute named `value`. |
| `r.doubled` | Gets the method, without calling it. |
| `r.doubled()` | Calls the method and gets its return value. |
| `print(r.value)` | Reads the attribute, then prints it. |
| `print(r.doubled())` | Calls the method, then prints its return value. |

`value` is not a special Python keyword meaning “give me the number.” The object's class or library decides whether this attribute exists and what it contains. See the [Python tutorial on classes](https://docs.python.org/3/tutorial/classes.html).

## 2. Run one small example

Here `Reading` is a class: a definition used to create objects. `Reading(6)` creates one object, `r`. In the class, `self` refers to that object; `__init__` sets its starting value. Focus on the last three lines first.

```python
class Reading:
    def __init__(self, value):
        self.value = value

    def doubled(self):
        return 2 * self.value

r = Reading(6)
print(r.value)       # 6
print(r.doubled())   # 12
```

`r.value` holds the integer `6`. `r.doubled()` calculates `2 * 6`; `return` sends `12` back to the caller. It does not print anything by itself. No argument is needed inside `doubled()` here: Python supplies `self` automatically.

To practice, open [the complete script](<../examples/08-01-Example 1 - Attributes and calls.py>) and run it, or use this command from the repository folder. It requires Python 3.9+ and no external packages or command-line arguments.

```text
python "examples/08-01-Example 1 - Attributes and calls.py"
```

The script includes the examples below. Its complete output is:

```text
6
12
12
6
None
int
False
True
```

## 3. What changes when parentheses move?

### Keep the method, or call it

```python
action = r.doubled   # Keep the method for later.
result = action()   # Call it now.
print(result)       # 12
```

`print(r.doubled)` displays a description such as `<bound method ...>`, not `12`. The exact description can vary. `print(r.doubled())` calls the method first and prints `12`.

### Print a value, or keep a value

```python
result = r.doubled()    # result is 12.
saved = print(r.value)  # Displays 6; saved is None.
print(saved)           # None
```

`print(...)` writes text to the terminal and returns `None`, meaning no useful result was returned. To use a computed value later, keep the result of the calculation, as in the first line. See [Python's built-in functions](https://docs.python.org/3/library/functions.html#print).

Read `print(r.doubled())` from the inside out: call `r.doubled()` → receive `12` → pass `12` to `print`. In `print(r.value)`, the parentheses belong to `print`; there is no call to `r.value`.

## 4. Applying this to Pyomo `.value`

This optional snippet needs an environment with Pyomo installed. It uses a starting value, not a solved optimization result.

```python
import pyomo.environ as pyo

m = pyo.ConcreteModel()
m.x = pyo.Var(initialize=6)
print(m.x)                 # x
print(m.x.value)           # 6
print(pyo.value(m.x))      # 6
print(pyo.value(2 * m.x))  # 12
```

`m.x` is a Pyomo variable object; printing it shows its name. `m.x.value` reads its current numeric value. `pyo.value(...)` calls Pyomo's evaluation function, which can also evaluate an expression. Neither operation runs a solver. An uninitialized variable can have `.value` equal to `None`; evaluating it with `pyo.value(...)` normally raises an error. See [Pyomo expression evaluation](https://pyomo.readthedocs.io/en/stable/explanation/philosophy/expressions/managing.html).

## 5. A quick check when unsure

For our `r` object, inspect the attribute before adding parentheses:

```python
print(type(r.value).__name__)  # int
print(callable(r.value))      # False
print(callable(r.doubled))    # True
```

`callable(...)` asks whether an object supports a call. `True` does not tell you which arguments to supply; check the function's definition or documentation. Here `r.value()` fails with `TypeError` because the number `6` cannot be called. An `AttributeError` instead means the requested attribute was not found.

Python uses **attribute** as a general name for content accessed through `object.name`. That content can be data or a method. This is why a method is also called an attribute; it does not mean that data and methods are used in the same way.

Some attributes, called properties, calculate a value when read; their documented syntax still omits `()`. You do not need to learn how properties are implemented yet. Decide from the object's documentation and type, not from the name `value` alone.

**Check your understanding:** `a = r.value`, `b = r.doubled`, and `c = r.doubled()` give you `6`, a method, and `12`, respectively. Only the last line calls `doubled`.

Validation: the complete script was run with Python 3.9.25 and 3.13.9; the optional snippet was run with Python 3.9.25 / Pyomo 6.3.0. All inputs are teaching data. No solver or real project data was used.
