import numpy as np
import pytest
from src.quantum.quantum_state import QuantumState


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
    


