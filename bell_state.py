from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

qc = QuantumCircuit(2) # two qubits

# Add a Hadamard gate to qubit 0
qc.h(0)

# Perform a controlled-X gate on qubit 1, controlled by qubit 0
qc.cx(0, 1)

print(qc.draw())

qc_meas = qc.copy()
qc_meas.measure_all()

sampler = StatevectorSampler()
job = sampler.run([qc_meas])
result = job.result()
# Get the first result's data from the classical register (default name is "meas")
counts = result[0].data.meas.get_counts()

print(counts)
