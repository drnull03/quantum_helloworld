from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Create a circuit with one qubit and one classical bit
qc = QuantumCircuit(1, 1)

# Put the qubit into superposition
qc.h(0)

# Measure the qubit
qc.measure(0, 0)

# Draw the circuit
print(qc.draw())

# Run the circuit on a local simulator
simulator = AerSimulator()
job = simulator.run(qc, shots=1000)

result = job.result()
counts = result.get_counts()

print("\nMeasurement results:")
print(counts)
