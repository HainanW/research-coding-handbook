# 03 — Example 2: Lot sizing with Pyomo / 03 — 示例 2：用 Pyomo 编制批量生产计划

## 1. The problem and the inputs / 1. 问题与输入

This beginner guide follows [lotsizing.py](../examples/03_example_02_lotsizing.py). Read it in order: understand the planning problem, translate equations into code, then inspect the solution. The script plans one product over five periods, balancing production setup, inventory holding, and backlog costs.
<!-- zh -->
本文面向新手，讲解 [lotsizing.py](../examples/03_example_02_lotsizing.py)。建议依次理解计划问题、公式与代码的对应关系，最后查看求解结果。脚本为一种产品安排五期生产，在生产准备、库存持有和欠交成本之间作出权衡。
<!-- /zh -->

| Input | Value | Meaning<br>含义 |
| --- | --- | --- |
| `model.T` | 1, 2, 3, 4, 5 | Periods<br>计划期 |
| `i0` | 5.0 | Initial inventory<br>初始库存 |
| `d` | {1: 5, 2: 7, 3: 6.2, 4: 3.1, 5: 1.7} | Demand by period<br>各期需求 |
| `P` | 5.0 | Capacity per period<br>每期产能 |
| `c` | 4.6 | Cost per active period<br>每个生产期的准备成本 |
| `h_pos` | 0.7 | Holding cost per unit per period<br>单位库存每期成本 |
| `h_neg` | 1.2 | Backlog cost per unit per period<br>单位欠交每期成本 |

Quantities use a consistent, unspecified product unit; costs use an unspecified currency unit. A period is not necessarily a day. Demand is known, production is available within the same period, and unmet demand carries forward as backlog rather than disappearing as lost sales.
<!-- zh -->
数量采用一致但未指定的产品单位，成本采用未指定的货币单位；一期不一定是一天。需求已知，当期生产可满足当期需求；未满足的需求作为欠交（backlog）带到后续期，而不是作为失销直接消失。
<!-- /zh -->

```python
import pyomo.environ as pyo
model = pyo.ConcreteModel()
model.T = pyo.RangeSet(5)
d = {1: 5.0, 2: 7.0, 3: 6.2, 4: 3.1, 5: 1.7}
```

`pyo` is a short alias for the imported module. `ConcreteModel()` creates a model object; `model.T` is an attribute on it. `RangeSet(5)` includes 1 through 5. The ordinary Python dictionary `d` maps an integer period to a numerical demand: `d[3]` returns `6.2`. Numerical keys and values need no quotes; `"6.2"` would be text.
<!-- zh -->
`pyo` 是导入模块的简写。`ConcreteModel()` 创建模型对象，`model.T` 是该对象的属性。`RangeSet(5)` 包含 1 到 5。普通 Python 字典（dict）`d` 将整数期号映射到需求数值：`d[3]` 返回 `6.2`。数值键和值不需要引号；`"6.2"` 才表示文本。
<!-- /zh -->

<!-- PAGE -->

## 2. What the solver must decide / 2. 求解器需要决定什么

Inputs are given numbers; decision variables are unknowns chosen by the solver. Creating a variable declares its allowed values; it does not assign the final production plan.
<!-- zh -->
输入是已知数；决策变量（decision variable）是由求解器选择的未知数。创建变量是在声明允许的取值范围，并不是已经给出了最终生产方案。
<!-- /zh -->

```python
model.y = pyo.Var(model.T, domain=pyo.Binary)
model.x = pyo.Var(model.T, domain=pyo.NonNegativeReals)
model.i = pyo.Var(model.T)
model.i_pos = pyo.Var(model.T, domain=pyo.NonNegativeReals)
model.i_neg = pyo.Var(model.T, domain=pyo.NonNegativeReals)
```

| Symbol<br>符号 | Code<br>代码 | Meaning and domain<br>含义与范围 |
| --- | --- | --- |
| y<sub>t</sub> | `model.y[t]` | Production enabled; 0 or 1<br>是否允许生产，0 或 1 |
| x<sub>t</sub> | `model.x[t]` | Production; nonnegative real<br>产量，非负实数 |
| i<sub>t</sub> | `model.i[t]` | Net ending inventory; real<br>期末净库存，实数 |
| i<sub>t</sub><sup>+</sup> | `model.i_pos[t]` | On-hand inventory; nonnegative<br>实物库存，非负 |
| i<sub>t</sub><sup>−</sup> | `model.i_neg[t]` | Backlog; nonnegative<br>欠交量，非负 |

There are 25 scalar variables: five binary and twenty continuous. Production may be fractional even though this particular solution has integer production amounts. The model is a mixed-integer linear program (MILP), not a continuous LP and not a rolling-horizon procedure.
<!-- zh -->
共有 25 个标量变量：5 个二元变量和 20 个连续变量。产量允许取小数，即使本次结果恰好是整数。该模型属于混合整数线性规划（MILP），不是纯连续线性规划，也不是滚动时域执行流程。
<!-- /zh -->

The inventory split lets positive inventory and backlog have different costs:
<!-- zh -->
将库存拆分后，可以分别计算正库存和欠交的不同成本：
<!-- /zh -->

<div class="equation">i<sub>t</sub> = i<sub>t</sub><sup>+</sup> − i<sub>t</sub><sup>−</sup></div>

For example, net inventory of −0.2 corresponds at optimum to zero stock and backlog of 0.2. The equality alone permits both parts to be positive. Here both costs are positive, so reducing both parts equally would reduce cost without changing net inventory; therefore an optimum does not keep both positive.
<!-- zh -->
例如，净库存为 −0.2 时，最优解中实物库存为 0、欠交为 0.2。仅靠等式并不禁止两部分同时为正；但本例两项成本都为正，同时等量减少两者能保持净库存不变并降低成本，因此最优解不会保留两者同时为正的状态。
<!-- /zh -->

<!-- PAGE -->

## 3. Equations become constraints / 3. 将公式变成约束

Conservation comes first: ending net inventory equals previous net inventory plus production minus demand. For period 1, use the given initial inventory instead of a nonexistent variable `i[0]`.
<!-- zh -->
首先是数量守恒：期末净库存等于上期净库存加本期生产、减本期需求。第 1 期使用给定的初始库存，而不是不存在的变量 `i[0]`。
<!-- /zh -->

<div class="equation">i<sub>1</sub> = 5 + x<sub>1</sub> − d<sub>1</sub><br>i<sub>t</sub> = i<sub>t−1</sub> + x<sub>t</sub> − d<sub>t</sub>, t = 2, …, 5</div>

```python
def inventory_rule(m, t):
    if t == m.T.first():
        return m.i[t] == i0 + m.x[t] - d[t]
    return m.i[t] == m.i[t - 1] + m.x[t] - d[t]

model.inventory = pyo.Constraint(model.T, rule=inventory_rule)
```

`def` defines a function; indentation identifies its body. Pyomo calls this rule once per period during construction, passing the model as `m` and the period as `t`. Pass the function name without parentheses. Here `==` builds a symbolic equality, not an assignment or an already computed numerical result.
<!-- zh -->
`def` 定义函数，缩进确定函数体。构建约束时，Pyomo 对每期调用一次规则函数，将模型传给 `m`，期号传给 `t`。传入函数名时不加括号。这里的 `==` 构造符号等式，不是赋值，也不是已经计算出的数值结果。
<!-- /zh -->

Production must also respect the on/off decision and capacity:
<!-- zh -->
生产还需要服从生产开关和产能上限：
<!-- /zh -->

<div class="equation">0 ≤ x<sub>t</sub> ≤ 5y<sub>t</sub>, y<sub>t</sub> ∈ {0, 1}</div>

```python
def prod_indicator_rule(m, t):
    return m.x[t] <= P * m.y[t]
```

If `y[t] = 0`, production must be zero. If `y[t] = 1`, production may range from 0 to 5. This is a Big-M constraint with the physically justified value M = P = 5; the nonnegative domain supplies the lower bound. The constraint permits `y=1, x=0`, but the positive setup cost makes that wasteful at optimum. The product is linear because `P` is a constant.
<!-- zh -->
若 `y[t] = 0`，产量必须为 0；若 `y[t] = 1`，产量可以在 0 到 5 之间。这是大 M 约束（Big-M constraint），其中 M = P = 5 来自实际设定的产能，非负变量域提供下界。约束允许 `y=1, x=0`，但正的准备成本使这种情况在最优解中没有意义。由于 `P` 是常数，这个乘积仍是线性的。
<!-- /zh -->

<!-- PAGE -->

## 4. Minimize cost and read the solution / 4. 最小化成本并理解结果

The objective adds setup, inventory, and backlog costs over all periods. Setup is charged for every active period, including consecutive active periods; it is not charged only when switching from off to on. No unit production cost appears in this script.
<!-- zh -->
目标函数累加所有期的准备、库存和欠交成本。每个生产期都收取准备成本，连续生产的各期也分别收费；并不是只在停产转为生产时收费。脚本没有单位生产成本。
<!-- /zh -->

<div class="equation">min Σ<sub>t=1,…,5</sub> (4.6y<sub>t</sub> + 0.7i<sub>t</sub><sup>+</sup> + 1.2i<sub>t</sub><sup>−</sup>)</div>

```python
def obj_rule(m):
    return sum(c * m.y[t] + h_pos * m.i_pos[t]
               + h_neg * m.i_neg[t] for t in m.T)

model.obj = pyo.Objective(rule=obj_rule)
solver = pyo.SolverFactory('appsi_highs')
solver.solve(model)
```

`sum(... for t in m.T)` builds one term per period and adds them. Pyomo minimizes by default. Pyomo describes the model; HiGHS solves it. This is the locally configured solver; the model's source header credits Pyomo and retains its BSD license notice. The accompanying [Pyomo license](licenses/LICENSE-pyomo.md) is included with this example.
<!-- zh -->
`sum(... for t in m.T)` 为每期生成一项并求和。Pyomo 默认最小化目标。Pyomo 负责描述模型，HiGHS 负责求解；这是本地脚本使用的求解器。脚本头部注明代码来源为 Pyomo，并保留 BSD 许可证声明。本示例同时附有 [Pyomo 许可证](licenses/LICENSE-pyomo.md)。
<!-- /zh -->

| t | Demand<br>需求 | y | x | i | i_pos | i_neg |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 5.0 | 1 | 3.0 | 3.0 | 3.0 | 0.0 |
| 2 | 7.0 | 1 | 5.0 | 1.0 | 1.0 | 0.0 |
| 3 | 6.2 | 1 | 5.0 | −0.2 | 0.0 | 0.2 |
| 4 | 3.1 | 1 | 5.0 | 1.7 | 1.7 | 0.0 |
| 5 | 1.7 | 0 | 0.0 | 0.0 | 0.0 | 0.0 |

These are locally verified results. Period 3 gives 1 + 5 − 6.2 = −0.2; period 4 clears that backlog: −0.2 + 5 − 3.1 = 1.7. Total cost is 4 × 4.6 + 5.7 × 0.7 + 0.2 × 1.2 = **22.63**. Initial stock 5 plus production 18 equals demand 23.
<!-- zh -->
以上为本地实际核验的结果。第 3 期：1 + 5 − 6.2 = −0.2；第 4 期清偿欠交：−0.2 + 5 − 3.1 = 1.7。总成本为 4 × 4.6 + 5.7 × 0.7 + 0.2 × 1.2 = **22.63**。初始库存 5 加总产量 18，等于总需求 23。
<!-- /zh -->

Zero terminal inventory is an outcome, not a terminal constraint. The script allows ending with backlog and paying its last-period cost. This teaching model has no service-level guarantee, multiple products, lead times, or machine sequencing.
<!-- zh -->
期末库存为零是求解结果，并非终端约束。脚本允许最后一期仍有欠交并支付该期欠交成本。这个教学模型没有服务水平保证、多产品、提前期或机器加工顺序。
<!-- /zh -->

<!-- PAGE -->

## 5. Inspect it in the Debug Console / 5. 在 Debug Console 中查看结果

Select a Python interpreter with Pyomo and highspy installed (the verified versions are in Section 6). Put a breakpoint on `for t in model.T:` after the solve and start debugging with F5. A highlighted line has not executed yet: if paused on `solver.solve(model)`, press F10 first. Enter each expression below separately in the Debug Console while paused after solving.
<!-- zh -->
选择已安装 Pyomo 和 highspy 的 Python 解释器（核验版本见第 6 节）。在求解之后的 `for t in model.T:` 行设置断点，按 F5 调试。高亮行尚未执行：若停在 `solver.solve(model)`，先按 F10。求解后暂停时，在 Debug Console 中逐条输入以下表达式。
<!-- /zh -->

```python
model.y[1].value
# 1.0

{t: model.y[t].value for t in model.T}
# {1: 1.0, 2: 1.0, 3: 1.0, 4: 1.0, 5: 0.0}

{t: round(pyo.value(model.i[t]), 3) for t in model.T}
# {1: 3.0, 2: 1.0, 3: -0.2, 4: 1.7, 5: 0.0}

pyo.value(model.obj)
# 22.63

model.y.pprint()
print(model.inventory[1].expr)
# i[1] == 5.0 + x[1] - 5.0
```

`model.y` is an indexed Pyomo component, not a Python dictionary. The expression `{t: model.y[t].value for t in model.T}` creates a new dictionary: each key is an integer period and each value is a float. `1.0` is a number; `"1.0"` is text. `pprint()` prints a detailed component table; `pyo.value()` evaluates a variable or expression numerically.
<!-- zh -->
`model.y` 是带索引的 Pyomo 组件，不是 Python 字典。表达式 `{t: model.y[t].value for t in model.T}` 创建新字典：键为整数期号，值为浮点数。`1.0` 是数值，`"1.0"` 是文本。`pprint()` 打印组件明细表，`pyo.value()` 将变量或表达式求值为数。
<!-- /zh -->

Before solving, `.value` is normally `None`, and `pyo.value()` on an uninitialized variable raises an error. A result like −0.20000000000000018 is floating-point representation, not an extra shortage. Round for display, not to change the model.
<!-- zh -->
求解前，`.value` 通常为 `None`，对未赋值变量调用 `pyo.value()` 会报错。−0.20000000000000018 来自浮点数表示，不代表额外欠交。四舍五入仅用于显示，不用于修改模型。
<!-- /zh -->

For a study edit, replace the existing solve line with the following to retain and check the solver result. This guide does not modify the original script.
<!-- zh -->
学习时可用下面两行替换原有求解行，保存并检查求解状态。本讲解没有修改原始脚本。
<!-- /zh -->

```python
results = solver.solve(model)
pyo.assert_optimal_termination(results)
```

Changing `d[3]` or `P` after model construction does not rebuild the existing symbolic constraints. Edit the input in the source and restart the whole script for a clean experiment. To observe construction, put a breakpoint inside `inventory_rule` and inspect `t` and `d[t]`.
<!-- zh -->
模型构建后修改 `d[3]` 或 `P`，不会重新生成已有符号约束。应修改源文件输入并重新运行整个脚本。若想观察构建过程，在 `inventory_rule` 函数内部设置断点，查看 `t` 和 `d[t]`。
<!-- /zh -->

<!-- PAGE -->

## 6. Reproduce and check the result / 6. 复现与检查结果

Activate that Python environment, then run these commands from the handbook root in PowerShell. The first runs the original example; the second records solver status and independent arithmetic checks; the third exports only the bilingual PDF from its Markdown source.
<!-- zh -->
激活上述 Python 环境后，在手册根目录的 PowerShell 中运行以下命令。第一条运行原始示例，第二条记录求解状态并独立复核算术，第三条仅从双语 Markdown 导出双语 PDF。
<!-- /zh -->

```powershell
python examples/03_example_02_lotsizing.py
python examples/verify_03_example_02.py
python tools/export_print.py docs/03-example-02-lotsizing.zh-CN.md
```

Verification used Python 3.12.13, Pyomo 6.10.1, and HiGHS 1.15.1 with the inputs in Section 1. HiGHS reported status `ok`, termination `optimal`, and matching lower and upper bounds of 22.63. The verification tolerance is 1e−7; this is our arithmetic check tolerance, not a claim that we changed solver tolerances.
<!-- zh -->
核验环境为 Python 3.12.13、Pyomo 6.10.1、HiGHS 1.15.1，输入见第 1 节。HiGHS 返回状态 `ok`、终止条件 `optimal`，下界与上界均为 22.63。复核容差为 1e−7，这是算术检查的容差，不表示修改过求解器容差。
<!-- /zh -->

The verification script checks every inventory balance, the positive/negative split, capacity, nonnegativity, binary values, and the independently reconstructed objective. These checks establish feasibility and cost consistency; the solver's optimal termination and bound agreement provide the optimality evidence. Execution was through the terminal, not a claimed interactive IDE session.
<!-- zh -->
核验脚本检查每一期库存平衡、正负库存分解、产能、非负性、二元值，以及独立重算的目标值。这些检查证明可行性和成本一致性；最优性的证据来自求解器的最优终止状态及上下界一致。实际运行通过终端完成，并非声称执行过 IDE 图形调试。
<!-- /zh -->

The source was untracked in the scheduling workspace at verification time; its handbook copy preserves the exact bytes. Its exact SHA-256 is recorded below and in `examples/results/03-example-02-lotsizing-verification.json`; no commit or push was performed.
<!-- zh -->
核验时，源文件在排程工作区尚未被 Git 跟踪；手册中的副本保持完全相同的文件内容。精确的 SHA-256 如下，并记录于 `examples/results/03-example-02-lotsizing-verification.json`；未执行提交或推送。
<!-- /zh -->

```text
04d1cc64b651ab96dc447faad5b14908e0d3
9983534aaa991233dae3e1349a37
```

Join the two lines to obtain the full hash. For further study, change the backlog cost, rebuild, and compare the production plan and cost components. Do not assume the old output remains correct after changing inputs.
<!-- zh -->
将两行连接即可得到完整哈希。后续练习可修改欠交成本，重新构建模型，对比生产方案和各项成本。修改输入后，不能假定旧结果仍然成立。
<!-- /zh -->

References: [local script](../examples/03_example_02_lotsizing.py); [Pyomo source example](https://github.com/Pyomo/pyomo/blob/main/examples/pyomobook/blocks-ch/lotsizing.py); [VS Code Python debugging](https://code.visualstudio.com/docs/python/debugging). Model behavior and numerical claims here were checked against the installed implementation and local execution.
<!-- zh -->
参考：[本地脚本](../examples/03_example_02_lotsizing.py)、[Pyomo 源码示例](https://github.com/Pyomo/pyomo/blob/main/examples/pyomobook/blocks-ch/lotsizing.py)、[VS Code Python 调试文档](https://code.visualstudio.com/docs/python/debugging)。本文的模型行为和数值结论以已安装实现及本地执行为核验依据。
<!-- /zh -->
