# 03 — Example 2: Lot sizing with Pyomo

## 1. The problem and the inputs

This beginner guide follows [lotsizing.py](../examples/03_example_02_lotsizing.py). Read it in order: understand the planning problem, translate equations into code, then inspect the solution. The script plans one product over five periods, balancing production setup, inventory holding, and backlog costs.

| Input | Value | Meaning|
| --- | --- | --- |
| `model.T` | 1, 2, 3, 4, 5 | Periods|
| `i0` | 5.0 | Initial inventory|
| `d` | {1: 5, 2: 7, 3: 6.2, 4: 3.1, 5: 1.7} | Demand by period|
| `P` | 5.0 | Capacity per period|
| `c` | 4.6 | Cost per active period|
| `h_pos` | 0.7 | Holding cost per unit per period|
| `h_neg` | 1.2 | Backlog cost per unit per period|

Quantities use a consistent, unspecified product unit; costs use an unspecified currency unit. A period is not necessarily a day. Demand is known, production is available within the same period, and unmet demand carries forward as backlog rather than disappearing as lost sales.

```python
import pyomo.environ as pyo
model = pyo.ConcreteModel()
model.T = pyo.RangeSet(5)
d = {1: 5.0, 2: 7.0, 3: 6.2, 4: 3.1, 5: 1.7}
```

`pyo` is a short alias for the imported module. `ConcreteModel()` creates a model object; `model.T` is an attribute on it. `RangeSet(5)` includes 1 through 5. The ordinary Python dictionary `d` maps an integer period to a numerical demand: `d[3]` returns `6.2`. Numerical keys and values need no quotes; `"6.2"` would be text.

<!-- PAGE -->

## 2. What the solver must decide

Inputs are given numbers; decision variables are unknowns chosen by the solver. Creating a variable declares its allowed values; it does not assign the final production plan.

```python
model.y = pyo.Var(model.T, domain=pyo.Binary)
model.x = pyo.Var(model.T, domain=pyo.NonNegativeReals)
model.i = pyo.Var(model.T)
model.i_pos = pyo.Var(model.T, domain=pyo.NonNegativeReals)
model.i_neg = pyo.Var(model.T, domain=pyo.NonNegativeReals)
```

| Symbol| Code| Meaning and domain|
| --- | --- | --- |
| y<sub>t</sub> | `model.y[t]` | Production enabled; 0 or 1|
| x<sub>t</sub> | `model.x[t]` | Production; nonnegative real|
| i<sub>t</sub> | `model.i[t]` | Net ending inventory; real|
| i<sub>t</sub><sup>+</sup> | `model.i_pos[t]` | On-hand inventory; nonnegative|
| i<sub>t</sub><sup>−</sup> | `model.i_neg[t]` | Backlog; nonnegative|

There are 25 scalar variables: five binary and twenty continuous. Production may be fractional even though this particular solution has integer production amounts. The model is a mixed-integer linear program (MILP), not a continuous LP and not a rolling-horizon procedure.

The inventory split lets positive inventory and backlog have different costs:

<div class="equation">i<sub>t</sub> = i<sub>t</sub><sup>+</sup> − i<sub>t</sub><sup>−</sup></div>

For example, net inventory of −0.2 corresponds at optimum to zero stock and backlog of 0.2. The equality alone permits both parts to be positive. Here both costs are positive, so reducing both parts equally would reduce cost without changing net inventory; therefore an optimum does not keep both positive.

<!-- PAGE -->

## 3. Equations become constraints

Conservation comes first: ending net inventory equals previous net inventory plus production minus demand. For period 1, use the given initial inventory instead of a nonexistent variable `i[0]`.

<div class="equation">i<sub>1</sub> = 5 + x<sub>1</sub> − d<sub>1</sub><br>i<sub>t</sub> = i<sub>t−1</sub> + x<sub>t</sub> − d<sub>t</sub>, t = 2, …, 5</div>

```python
def inventory_rule(m, t):
    if t == m.T.first():
        return m.i[t] == i0 + m.x[t] - d[t]
    return m.i[t] == m.i[t - 1] + m.x[t] - d[t]

model.inventory = pyo.Constraint(model.T, rule=inventory_rule)
```

`def` defines a function; indentation identifies its body. Pyomo calls this rule once per period during construction, passing the model as `m` and the period as `t`. Pass the function name without parentheses. Here `==` builds a symbolic equality, not an assignment or an already computed numerical result.

Production must also respect the on/off decision and capacity:

<div class="equation">0 ≤ x<sub>t</sub> ≤ 5y<sub>t</sub>, y<sub>t</sub> ∈ {0, 1}</div>

```python
def prod_indicator_rule(m, t):
    return m.x[t] <= P * m.y[t]
```

If `y[t] = 0`, production must be zero. If `y[t] = 1`, production may range from 0 to 5. This is a Big-M constraint with the physically justified value M = P = 5; the nonnegative domain supplies the lower bound. The constraint permits `y=1, x=0`, but the positive setup cost makes that wasteful at optimum. The product is linear because `P` is a constant.

<!-- PAGE -->

## 4. Minimize cost and read the solution

The objective adds setup, inventory, and backlog costs over all periods. Setup is charged for every active period, including consecutive active periods; it is not charged only when switching from off to on. No unit production cost appears in this script.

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

| t | Demand| y | x | i | i_pos | i_neg |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 5.0 | 1 | 3.0 | 3.0 | 3.0 | 0.0 |
| 2 | 7.0 | 1 | 5.0 | 1.0 | 1.0 | 0.0 |
| 3 | 6.2 | 1 | 5.0 | −0.2 | 0.0 | 0.2 |
| 4 | 3.1 | 1 | 5.0 | 1.7 | 1.7 | 0.0 |
| 5 | 1.7 | 0 | 0.0 | 0.0 | 0.0 | 0.0 |

These are locally verified results. Period 3 gives 1 + 5 − 6.2 = −0.2; period 4 clears that backlog: −0.2 + 5 − 3.1 = 1.7. Total cost is 4 × 4.6 + 5.7 × 0.7 + 0.2 × 1.2 = **22.63**. Initial stock 5 plus production 18 equals demand 23.

Zero terminal inventory is an outcome, not a terminal constraint. The script allows ending with backlog and paying its last-period cost. This teaching model has no service-level guarantee, multiple products, lead times, or machine sequencing.

<!-- PAGE -->

## 5. Inspect it in the Debug Console

Select a Python interpreter with Pyomo and highspy installed (the verified versions are in Section 6). Put a breakpoint on `for t in model.T:` after the solve and start debugging with F5. A highlighted line has not executed yet: if paused on `solver.solve(model)`, press F10 first. Enter each expression below separately in the Debug Console while paused after solving.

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

Before solving, `.value` is normally `None`, and `pyo.value()` on an uninitialized variable raises an error. A result like −0.20000000000000018 is floating-point representation, not an extra shortage. Round for display, not to change the model.

For a study edit, replace the existing solve line with the following to retain and check the solver result. This guide does not modify the original script.

```python
results = solver.solve(model)
pyo.assert_optimal_termination(results)
```

Changing `d[3]` or `P` after model construction does not rebuild the existing symbolic constraints. Edit the input in the source and restart the whole script for a clean experiment. To observe construction, put a breakpoint inside `inventory_rule` and inspect `t` and `d[t]`.

<!-- PAGE -->

## 6. Reproduce and check the result

Activate that Python environment, then run these commands from the handbook root in PowerShell. The first runs the original example; the second records solver status and independent arithmetic checks; the third exports only the bilingual PDF from its Markdown source.

```powershell
python examples/03_example_02_lotsizing.py
python examples/verify_03_example_02.py
python tools/export_print.py docs/03-example-02-lotsizing.zh-CN.md
```

Verification used Python 3.12.13, Pyomo 6.10.1, and HiGHS 1.15.1 with the inputs in Section 1. HiGHS reported status `ok`, termination `optimal`, and matching lower and upper bounds of 22.63. The verification tolerance is 1e−7; this is our arithmetic check tolerance, not a claim that we changed solver tolerances.

The verification script checks every inventory balance, the positive/negative split, capacity, nonnegativity, binary values, and the independently reconstructed objective. These checks establish feasibility and cost consistency; the solver's optimal termination and bound agreement provide the optimality evidence. Execution was through the terminal, not a claimed interactive IDE session.

The source was untracked in the scheduling workspace at verification time; its handbook copy preserves the exact bytes. Its exact SHA-256 is recorded below and in `examples/results/03-example-02-lotsizing-verification.json`; no commit or push was performed.

```text
04d1cc64b651ab96dc447faad5b14908e0d3
9983534aaa991233dae3e1349a37
```

Join the two lines to obtain the full hash. For further study, change the backlog cost, rebuild, and compare the production plan and cost components. Do not assume the old output remains correct after changing inputs.

References: [local script](../examples/03_example_02_lotsizing.py); [Pyomo source example](https://github.com/Pyomo/pyomo/blob/main/examples/pyomobook/blocks-ch/lotsizing.py); [VS Code Python debugging](https://code.visualstudio.com/docs/python/debugging). Model behavior and numerical claims here were checked against the installed implementation and local execution.
