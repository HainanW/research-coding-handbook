# 08-01 — Example 1: Attributes, calls, and printing / 属性、调用与打印

<!-- print:omit -->
[返回手册](../README.zh-CN.md) · [第 08 章](08-main-python-classes.zh-CN.md) · [English edition](<08-01-Example 1 - Attributes and calls.md>) · [双语 PDF](<print/08-01-Example 1 - Attributes and calls.zh-CN.pdf>)
<!-- /print:omit -->

## 1. Three operations to separate / 先分清三件事

**An object can store data and provide operations.** Start with a familiar list:

**一个对象可以保存数据，也可以提供操作。** 先看一个列表：

```python
numbers = [10, 20]
numbers.append(30)
print(numbers)  # [10, 20, 30]
```

`numbers` is an object: a particular list. `append` is an operation that the list provides. `numbers.append(30)` means “add `30` to this list.” A function used as an object's operation is called a **method**.

`numbers` 是一个对象（object），具体来说是一个列表。`append` 是列表提供的操作；`numbers.append(30)` 就是“给这个列表添加 `30`”。这样作为对象的操作来使用的函数，叫作**方法（method）**。

In the next example, `r.value` reads stored data, while `r.doubled()` performs a calculation. Focus on **reading data versus calling an operation** first.

下面的例子中，`r.value` 读取保存的数据，`r.doubled()` 执行翻倍计算。先分清**“取数据”和“做操作”**，再看括号放在哪里。

| Expression<br>写法 | What it does<br>含义 |
| --- | --- |
| `r.value` | Reads the attribute named `value`.<br>读取名为 `value` 的属性。 |
| `r.doubled` | Gets the method, without calling it.<br>取得方法本身，暂不调用。 |
| `r.doubled()` | Calls the method and gets its return value.<br>调用方法，取得返回值。 |
| `print(r.value)` | Reads the attribute, then prints it.<br>先读取属性，再打印。 |
| `print(r.doubled())` | Calls the method, then prints its return value.<br>先调用方法，再打印返回值。 |

`value` is not a special Python keyword meaning “give me the number.” The object's class or library decides whether this attribute exists and what it contains. See the [Python tutorial on classes](https://docs.python.org/3/tutorial/classes.html).

`value` 不是“取出数值”的 Python 特殊关键字。有没有这个属性、里面是什么，由对象所属的类或库决定。参见上面的 Python 官方教程链接。

## 2. Run one small example / 先运行一个小例子

Here `Reading` is a class: a definition used to create objects. `Reading(6)` creates one object, `r`. In the class, `self` refers to that object; `__init__` sets its starting value. Focus on the last three lines first.

这里的 `Reading` 是类（class），用于定义如何创建对象。`Reading(6)` 创建了对象 `r`；类里面的 `self` 指这个对象，`__init__` 设置它的初始值。可以先重点看最后三行。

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

`r.value` 保存整数 `6`。`r.doubled()` 计算 `2 * 6`，`return` 把 `12` 交还给调用处，本身不会打印。这里的 `doubled()` 不需要手动传入实参：Python 会自动提供 `self`。

To practice, open [the complete script](<../examples/08-01-Example 1 - Attributes and calls.py>) and run it, or use this command from the repository folder. It requires Python 3.9+ and no external packages or command-line arguments.

练习时打开上面的完整脚本运行，或在仓库文件夹中执行以下命令。需要 Python 3.9 或更高版本，无需额外安装包，也无需输入命令行实参。

```text
python "examples/08-01-Example 1 - Attributes and calls.py"
```

The script includes the examples below. Its complete output is:

脚本也包含后文的例子，完整输出如下：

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

## 3. What changes when parentheses move? / 括号位置改变了什么？

### Keep the method, or call it / 保存方法与调用方法

```python
action = r.doubled   # Keep the method for later.
result = action()   # Call it now.
print(result)       # 12
```

`print(r.doubled)` displays a description such as `<bound method ...>`, not `12`. The exact description can vary. `print(r.doubled())` calls the method first and prints `12`.

第一行先保存方法，第二行才调用。`print(r.doubled)` 显示的是类似 `<bound method ...>` 的方法描述，具体文字可能不同；`print(r.doubled())` 则先调用方法，再打印 `12`。

### Print a value, or keep a value / 显示数值与保存数值

```python
result = r.doubled()    # result is 12.
saved = print(r.value)  # Displays 6; saved is None.
print(saved)           # None
```

`print(...)` writes text to the terminal and returns `None`, meaning no useful result was returned. To use a computed value later, keep the result of the calculation, as in the first line. See [Python's built-in functions](https://docs.python.org/3/library/functions.html#print).

`print(...)` 把文字显示在终端，返回值是 `None`，表示没有返回可用结果。所以第二行虽然显示了 `6`，`saved` 保存的却是 `None`。后面还要计算时，应像第一行那样保存计算结果。参见上面的 Python 内置函数文档。

Read `print(r.doubled())` from the inside out: call `r.doubled()` → receive `12` → pass `12` to `print`. In `print(r.value)`, the parentheses belong to `print`; there is no call to `r.value`.

把 `print(r.doubled())` 从里向外读：调用 `r.doubled()` → 得到 `12` → 把 `12` 交给 `print`。在 `print(r.value)` 中，括号属于 `print`，并没有调用 `r.value`。

## 4. Applying this to Pyomo `.value` / 对照 Pyomo 的写法

This optional snippet needs an environment with Pyomo installed. It uses a starting value, not a solved optimization result.

这个可选例子需要已安装 Pyomo 的环境。这里用的是初始值，不是优化求解结果。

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

`m.x` 是 Pyomo 变量对象，直接打印显示它的名字。`m.x.value` 读取当前数值；`pyo.value(...)` 调用 Pyomo 的求值函数，也能计算表达式的值。两者都不会运行求解器。未赋值的变量，其 `.value` 可能是 `None`，用默认的 `pyo.value(...)` 求值通常会报错。参见上面的 Pyomo 官方文档。

## 5. A quick check when unsure / 拿不准时怎么查？

For our `r` object, inspect the attribute before adding parentheses:

对于本例的 `r`，先查看属性，再决定是否加括号：

```python
print(type(r.value).__name__)  # int
print(callable(r.value))      # False
print(callable(r.doubled))    # True
```

`callable(...)` asks whether an object supports a call. `True` does not tell you which arguments to supply; check the function's definition or documentation. Here `r.value()` fails with `TypeError` because the number `6` cannot be called. An `AttributeError` instead means the requested attribute was not found.

`callable(...)` 检查对象能否被调用。即使结果是 `True`，要传哪些实参仍需查看函数定义或文档。本例写 `r.value()` 会出现 `TypeError`，因为整数 `6` 不能被调用；如果是 `AttributeError`，则表示没有找到所访问的属性。

Python uses **attribute** as a general name for content accessed through `object.name`. That content can be data or a method. This is why a method is also called an attribute; it does not mean that data and methods are used in the same way.

Python 把通过 `对象.名字` 访问的内容统称为**属性（attribute）**。内容可能是数据，也可能是方法。所以“方法也是属性”说的是分类关系，不表示数据和方法的用法一样。

Some attributes, called properties, calculate a value when read; their documented syntax still omits `()`. You do not need to learn how properties are implemented yet. Decide from the object's documentation and type, not from the name `value` alone.

有些属性称为 property，读取时会进行计算，但按文档使用时仍不加 `()`。现阶段不必研究它的实现；要看对象的文档和类型，不能仅凭 `value` 这个名字判断。

**Check your understanding:** `a = r.value`, `b = r.doubled`, and `c = r.doubled()` give you `6`, a method, and `12`, respectively. Only the last line calls `doubled`.

**自查：** `a = r.value`、`b = r.doubled`、`c = r.doubled()` 分别得到 `6`、一个方法和 `12`；只有最后一条调用了 `doubled`。

Validation: the complete script was run with Python 3.9.25 and 3.13.9; the optional snippet was run with Python 3.9.25 / Pyomo 6.3.0. All inputs are teaching data. No solver or real project data was used.

验证记录：完整脚本已使用 Python 3.9.25 和 3.13.9 运行；可选例子使用 Python 3.9.25 / Pyomo 6.3.0 运行。全部为教学数据，未使用求解器或实际项目数据。
