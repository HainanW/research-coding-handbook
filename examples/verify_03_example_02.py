"""Run the teaching example and independently check its numerical solution."""
import contextlib
import hashlib
import io
import json
import platform
import runpy
from datetime import datetime, timezone
from pathlib import Path

import highspy
import pyomo
import pyomo.environ as pyo

HERE = Path(__file__).resolve().parent
SOURCE = HERE / '03_example_02_lotsizing.py'


def main():
    captured = io.StringIO()
    with contextlib.redirect_stdout(captured):
        ns = runpy.run_path(str(SOURCE))
    m = ns['model']
    # The original script discards its SolverResults; solve again to retain it.
    result = ns['solver'].solve(m)
    pyo.assert_optimal_termination(result)
    tol = 1e-7
    residuals = []
    rows = []
    previous = ns['i0']
    cost = 0.0
    for t in m.T:
        row = {'t': t, 'd': ns['d'][t]}
        row.update({k: pyo.value(getattr(m, k)[t])
                    for k in ('x', 'y', 'i', 'i_pos', 'i_neg')})
        x, y, inv, pos, neg = (row[k] for k in ('x', 'y', 'i', 'i_pos', 'i_neg'))
        residuals.extend([abs(inv - (previous + x - row['d'])),
                          abs(inv - (pos - neg)), max(0, x - ns['P'] * y),
                          max(0, -x, -pos, -neg), min(abs(y), abs(y - 1))])
        cost += ns['c'] * y + ns['h_pos'] * pos + ns['h_neg'] * neg
        previous = inv
        rows.append(row)
    assert max(residuals) <= tol
    assert abs(cost - pyo.value(m.obj)) <= tol
    assert abs(result.problem.lower_bound - cost) <= tol
    assert abs(result.problem.upper_bound - cost) <= tol
    # Confirm installed default domains and objective direction as documented.
    assert m.i[1].domain is pyo.Reals
    assert m.obj.sense == pyo.minimize
    record = {
        'executed_at_utc': datetime.now(timezone.utc).isoformat(),
        'source': 'examples/03_example_02_lotsizing.py',
        'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        'python': platform.python_version(), 'pyomo': pyomo.__version__,
        'highs': highspy.Highs().version(), 'solver': 'appsi_highs',
        'solver_options': 'defaults', 'status': str(result.solver.status),
        'termination': str(result.solver.termination_condition),
        'lower_bound': result.problem.lower_bound,
        'upper_bound': result.problem.upper_bound,
        'check_tolerance': tol, 'max_constraint_violation': max(residuals),
        'objective_independently_recomputed': cost,
        'inputs': {k: ns[k] for k in ('i0', 'c', 'h_pos', 'h_neg', 'P', 'd')},
        'rows': rows, 'original_stdout': captured.getvalue(),
        'execution': 'Original script via runpy, then second solve to retain status',
        'checks': 'balances, split, capacity, domains, objective, solver bounds',
    }
    out = HERE / 'results'
    out.mkdir(exist_ok=True)
    (out / '03-example-02-lotsizing-verification.json').write_text(json.dumps(record, indent=2), encoding='utf-8')
    print(json.dumps(record, indent=2))


if __name__ == '__main__':
    main()
