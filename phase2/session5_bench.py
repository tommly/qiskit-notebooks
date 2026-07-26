from qiskit import QuantumCircuit
from qiskit.circuit import ParameterVector
import sys, time, resource
from qiskit_aer.noise import NoiseModel, depolarizing_error
from qiskit_ibm_runtime import SamplerV2 as Sampler
from qiskit_aer import AerSimulator
import numpy as np




def hea(n, reps, entanglement="linear", clifford=False):
    qc = QuantumCircuit(n)
    if not clifford:
        p = ParameterVector("θ", 2 * n * (reps + 1))      # RY+RZ per qubit per layer
        k = 0
    for r in range(reps + 1):
        for q in range(n):
            if clifford:
                qc.h(q)
                qc.s(q)
            else:
                qc.ry(p[k], q); k += 1
                qc.rz(p[k], q); k += 1
        if r < reps:
            if entanglement == "linear":
                for q in range(n - 1):
                    qc.cx(q, q + 1)
            else:                                     # "full": all-to-all
                for i in range(n):
                    for j in range(i + 1, n):
                        qc.cx(i, j)
            qc.barrier()
    return qc

method = sys.argv[1]
kwargs = {"method": method}
if method == "density_matrix":
    nm = NoiseModel()
    nm.add_all_qubit_quantum_error(depolarizing_error(0.01, 2), ["cx"])
    kwargs["noise_model"] = nm
qc = hea(12, 2, clifford=(method == 'stabilizer'))

if qc.num_parameters > 0:                 # skip for the Clifford/stabilizer variant
    rng = np.random.default_rng(42)       # fixed seed so all four methods use the "same" circuit
    qc = qc.assign_parameters(rng.uniform(0, 2 * np.pi, qc.num_parameters))

qc.measure_all() 

t0 = time.perf_counter()
Sampler(mode=AerSimulator(**kwargs)).run([qc], shots=2048).result()
rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024**2 
print(f"{method}, runtime: {time.perf_counter() - t0} s, rss: {rss} MB")




# Run results:

# (thomasmlynarski) (base) thomasmlynarski@MacBook-Pro Downloads % for m in statevector density_matrix matrix_product_state stabilizer; do python bench.py "$m"
# done
# statevector, runtime: 0.00884637504350394 s, rss: 119.078125 MB
# density_matrix, runtime: 5.064908457978163 s, rss: 375.59375 MB
# matrix_product_state, runtime: 0.032550625037401915 s, rss: 122.40625 MB
# stabilizer, runtime: 0.014822957979049534 s, rss: 124.921875 MB
