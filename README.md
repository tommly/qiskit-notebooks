# qiskit-notebooks

Working notebooks from a self-directed Qiskit crash course — modern
primitives (`SamplerV2`/`EstimatorV2`), circuit transpilation, and
variational algorithms, run against Qiskit 2.4.2 / qiskit-aer 0.17.2 /
qiskit-ibm-runtime 0.47.0 on Python 3.12.

Write-ups for some of this work are posted at
[thomasmlynarski.com](https://thomasmlynarski.com):

- [Modern Qiskit, part 0: primitives and the patterns workflow](https://thomasmlynarski.com/posts/qiskit-part-0-primitives/)
- [Modern Qiskit, part 1: the compiler is the subject](https://thomasmlynarski.com/posts/qiskit-part-1-transpilation/)

## Contents

| Notebook | Topic |
|---|---|
| `phase0/session2.ipynb` | Environment setup, first circuits |
| `phase0/session3.ipynb` | Bell state via `SamplerV2` |
| `phase0/session4.ipynb` | GHZ state, `EstimatorV2` on the Bell state |
| `phase1/session1.ipynb` | Parameterized circuits (`Parameter`, `ParameterVector`) |
| `phase1/session2.ipynb` | Parameter sweeps as a single PUB |
| `phase1/session3_session4.ipynb` | Hand-built hardware-efficient ansatz; transpilation |
| `phase1/session5.ipynb` | Transpiling to fake backends, depth/2q-gate counts |
| `phase1/session6.ipynb` | QASM3 import/export |
| `phase2/session1.ipynb` | Variational algorithms on primitives |
| `phase2/session2.ipynb` | Continued variational work |

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate       # .venv\Scripts\activate on Windows
pip install -r requirements.txt
jupyter notebook
```

## Notes

- Backends are simulated (`AerSimulator`) or fake-hardware snapshots
  (`qiskit_ibm_runtime.fake_provider`) — no IBM Quantum account or API
  token is required to run any of these.
- Uses the current primitives-based Qiskit workflow throughout
  (`generate_preset_pass_manager` → `SamplerV2`/`EstimatorV2`), not the
  deprecated `execute()`/`opflow`/`qiskit.algorithms` APIs from
  Qiskit 0.x.
