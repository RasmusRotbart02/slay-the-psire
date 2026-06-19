import numpy as np
import pytest
from src.quantum.quantum_state import QuantumState, SingleQubitGate


TRIALS = 1000

def test_initialization_single_qubit():
    """Test that a single qubit starts in |0> state."""
    qs = QuantumState(1)
    assert qs.size == 1
    assert len(qs.state) == 2
    assert qs.state[0] == 1.0 + 0j  # |0> state
    assert qs.state[1] == 0.0

def test_initialization_multiple_qubits():
    """Test multiple qubits initialize correctly."""
    qs = QuantumState(3)
    assert qs.size == 3
    assert len(qs.state) == 8  # 2^3
    assert qs.state[0] == 1.0  # |000>
   
def test_X_single_qubit():
    qs = QuantumState(1)
    qs.apply_single_qubit_gate(SingleQubitGate.X, 0)
    expected = np.array([0 + 0j, 1 + 0j]) # Expect |0> -> |1>
    assert np.allclose(qs.state, expected)

def test_X_multi_qubit():
    qs = QuantumState(3)
    qs.apply_single_qubit_gate(SingleQubitGate.X, 1)
    expected = np.array([0 + 0j, 0 + 0j, 1 + 0j, 0 + 0j,
                         0 + 0j, 0 + 0j, 0 + 0j, 0 + 0j]) # |000> -> |010>
    assert np.allclose(qs.state, expected)
    assert qs._is_normalized() == True

def test_H_multi_qubit():
    """H on q0 of |00> gives 1/√2 (|00> + |10>), q1 unchanged"""
    qs = QuantumState(2)
    qs.apply_single_qubit_gate(SingleQubitGate.H, 0)
    expected = np.array([1/np.sqrt(2), 0, 1/np.sqrt(2), 0])
    assert np.allclose(qs.state, expected)

def test_H_normalized():
    qs = QuantumState(1)
    qs.apply_single_qubit_gate(SingleQubitGate.H, 0)
    assert qs._is_normalized()

def test_Z_then_H_on_plus_gives_one():
    """The combo: H -> Z -> H deterministically gives |1> (kills enemy)"""
    qs = QuantumState(1)
    qs.apply_single_qubit_gate(SingleQubitGate.H, 0)  # |0> -> |+>
    qs.apply_single_qubit_gate(SingleQubitGate.Z, 0)  # |+> -> |->
    qs.apply_single_qubit_gate(SingleQubitGate.H, 0)  # |-> -> |1>
    expected = np.array([0 + 0j, 1 + 0j])
    assert np.allclose(qs.state, expected)

def test_cx_00_unchanged():
    qs = QuantumState(2)
    qs.apply_controlled_gate(SingleQubitGate.X, control=0, target=1)
    expected = np.array([1 + 0j, 0 + 0j, 0 + 0j, 0 + 0j]) # state |00>
    assert np.allclose(qs.state, expected)

def test_cx_10_flips_to_11():
    qs = QuantumState(2)
    qs.apply_single_qubit_gate(SingleQubitGate.X, 0)
    qs.apply_controlled_gate(SingleQubitGate.X, control=0, target=1) # |10> -> |11>
    expected = np.array([0 + 0j, 0 + 0j, 0 + 0j, 1 + 0j]) # state |11>
    assert np.allclose(qs.state, expected)

def test_cx_010_flips_to_110():
    qs = QuantumState(3)
    qs.apply_single_qubit_gate(SingleQubitGate.X, 1) # new state: |010>
    qs.apply_controlled_gate(SingleQubitGate.X, control=1, target=0) # |010> -> |110>
    expected = np.array([0 + 0j, 0 + 0j, 0 + 0j, 0 + 0j,
                         0 + 0j, 0 + 0j, 1 + 0j, 0 + 0j]) # state |110> 
    assert np.allclose(qs.state, expected)

def test_H_CX_creates_bell_state():
    """H on q0 then CX creates the Bell state 1/√2 (|00> + |11>)"""
    qs = QuantumState(2)
    qs.apply_single_qubit_gate(SingleQubitGate.H, 0)
    qs.apply_controlled_gate(SingleQubitGate.X, control=0, target=1)
    expected = np.array([1/np.sqrt(2), 0, 0, 1/np.sqrt(2)])
    assert np.allclose(qs.state, expected)
    assert qs._is_normalized()

# ----------------------  Measurement Tests ----------------------  
def test_H_measurement():
    """Measurement after H gate collapses qubit to 0 or 1 with approx. equal probability."""
    ones = 0
    for _ in range(TRIALS):
        qs = QuantumState(1)
        qs.apply_single_qubit_gate(SingleQubitGate.H, 0)
        if qs.measure(0):
            ones += 1
    ratio = ones / TRIALS
    assert abs(ratio - 0.5) < 0.1

def test_measure_single_qubit_always_1():
    ones = 0
    for _ in range(TRIALS):
        qs = QuantumState(1)
        qs.apply_single_qubit_gate(SingleQubitGate.X, 0)
        mes = qs.measure(0)
        assert(qs.size == 0) # Enemmy / qubit is removed from statevector
        if mes:
            ones += 1
    ratio = ones / TRIALS
    assert ratio == 1.0

def test_measure_single_qubit_always_0():
    ones = 0
    for _ in range(TRIALS):
        qs = QuantumState(1)
        mes = qs.measure(0)
        assert(qs.size == 1)
        if mes:
            ones += 1
    ratio = ones / TRIALS
    assert ratio == 0.0

def test_bell_state_collapses_correctly():
    """Measurement in Bell state collapses to |11> or |00>"""
    for _ in range(TRIALS):
        qs = QuantumState(2)
        qs.apply_single_qubit_gate(SingleQubitGate.H, 0)
        qs.apply_controlled_gate(SingleQubitGate.X, control=0, target=1)  # 1/√2(|00> + |11>)
        
        result = qs.measure(0)
        assert qs._is_normalized()
        
        if result:  # measured |1> → qubit is removed and remaining qubit is in |1> state
            assert qs.size == 1
            assert np.allclose(qs.state, [0 + 0j, 1 + 0j])  # remaining qubit is |1>
        else:       # measured |0> → qubit stays and new state is |00>
            assert qs.size == 2
            assert np.allclose(qs.state, [1 + 0j, 0 + 0j, 0 + 0j, 0 + 0j])  # collapsed to |00>

def test_measure_middle_qubit_in_010():
    qs = QuantumState(3)
    qs.apply_single_qubit_gate(SingleQubitGate.X, 1)  # |010>
    result = qs.measure(1)
    assert result == True
    assert qs.size == 2
    assert np.allclose(qs.state, [1 + 0j, 0 + 0j, 0 + 0j, 0 + 0j])  # |00>
    assert qs._is_normalized()