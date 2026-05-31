"""This module implements important operations on quantum states."""

# Student-TODO: Implement the QuantumState class
# so that it can represent the state of a set of qubits.
from __future__ import annotations

from typing import TYPE_CHECKING

from src.rendering import TextAlign

if TYPE_CHECKING:
    from src.rendering import Renderer

import numpy as np
from enum import Enum, auto

# Helper Matrices
I = np.eye(2, dtype=complex)

PROJECTOR_0 = np.array([
    [1, 0],
    [0, 0]
], dtype=complex) # |0><0| for CX gate

PROJECTOR_1 = np.array([
    [0, 0],
    [0, 1]
], dtype=complex) # |1><1| for CX gate

# Single Qubit Gates
X = np.array([
    [0, 1],
    [1, 0]
], dtype=complex)

Y = np.array([
    [0, -1j],
    [1j, 0]
], dtype=complex)

Z = np.array([
    [1, 0],
    [0, -1]
], dtype=complex)

H = (1 / np.sqrt(2)) * np.array([
    [1, 1],
    [1, -1]
], dtype=complex)

# Multi-Qubit Gates
SX = 0.5 * np.array([
    [1 + 1j, 1 - 1j],
    [1 - 1j, 1 + 1j]
], dtype=complex)




class SingleQubitGate(Enum):
    X = auto()
    Y = auto()
    Z = auto()
    H = auto()
    SX = auto()

class MultiQubitGate(Enum):
    CX = auto()

SINGLE_QUBIT_MATRIX = {
    SingleQubitGate.X: X,
    SingleQubitGate.H: H,
    SingleQubitGate.Z: Z,
    SingleQubitGate.SX: SX,
}

class QuantumState:
    """Represents a simulated quantum state."""

    size: int

    def __init__(self, size: int) -> None:
        """Initialize a quantum state with the given number of qubits.

        Args:
            size (int): The number of qubits in the state.
        """
        self.size = size
        self.state = np.zeros(2**size, dtype=complex)
        self.is_entangled = False
        # Start in state |00...0>
        self.state[0] = 1.0 

    def apply_single_qubit_gate(self, gate: SingleQubitGate, target: int) -> None:
        """ Applies single qubit gate to state vector

        Args:
            gate (SingleQubitGate): Gate to be applied (e.g. H,X,...)
            target (int): targeted qubit
        """
        
        if not isinstance(gate, SingleQubitGate):
            raise ValueError(gate)

        # If gate applied to k-th qubit, apply gate matrix at k-th position, else identity matrix
        matrices = [SINGLE_QUBIT_MATRIX[gate] if j == target else I for j in range(self.size)]
        
        # Build the kronecker product to get the operator matrix
        operator = matrices[0]
        for mat in matrices[1:]:
            operator = np.kron(operator, mat)
        
        # Update state with operator matrix
        self.state = operator @ self.state


    def apply_cx_gate(self, control: int, target: int) -> None:
        """Applies CX (CNOT) gate to the state vector.

        Args:
            control (int): control qubit
            target (int): targeted qubit
        """
        
        # Build operator for CNOT with decomposition
        # CX = c + t
        # c = (P0 [at control idc] ⊗ I ⊗ ... ⊗ I)
        # t = (P1 [at control idc] ⊗ ... ⊗ X [at target idc] ⊗ ... ⊗ I)
        
        c_matrices = [PROJECTOR_0 if j == control else I for j in range(self.size)]
        t_matrices = [PROJECTOR_1 if j == control 
                      else X if j == target
                      else I for j in range(self.size)]
        c_operator = c_matrices[0]
        t_operator = t_matrices[0]
        
        for i in range(1, self.size):
            c_operator = np.kron(c_operator, c_matrices[i])
            t_operator = np.kron(t_operator, t_matrices[i])
        self.state = (c_operator + t_operator) @ self.state 


    def reset_state(self) -> None:
        """Resets the state vector to 0 state.
        """
        self.state = np.zeros(2**self.size, dtype=complex)
        self.state[0] = 1.0


    def measure(self, target: int) -> bool:
        """Measures one qubit of state vector.
        https://quantumcomputing.stackexchange.com/questions/1206/how-does-measurement-of-one-qubit-affect-the-others
        
        Args:
            target (int): targeted qubit

        Returns:
            bool: True if measured in 1 state else False 
        """
        # Create mask which filters all indices (containing amplitues) in state vector where target is 1
        mask = (np.arange(2**self.size) >> (self.size - 1 - target)) & 1
        prob_one = np.sum(np.abs(self.state[mask == 1])**2) 
        probabilites = [1 - prob_one, prob_one] # Probs. for [0, 1] measurement
        val = np.random.choice(np.arange(0, 2), p=probabilites)
        
        # TODO Update state vector accordingly
        return val == 1


    def _is_normalized(self) -> bool:
        """Check if state vector is normalized.

        Returns:
            bool: True if state vector normalized else False
        """
        # Use isclode to avoid rounding errors
        return np.isclose(np.sum(np.abs(self.state)**2), 1.0)


    def render(self, x: int, y: int, renderer: Renderer) -> None:
        """Render the quantum state in the game.

        Non-separable qubits are rendered together (e.g. "│00❭").
        Separable qubits are rendered individually (e.g. "│0❭ ⊗ │0❭").

        Args:
            x (int): The x-coordinate of the center of the state.
            y (int): The y-coordinate of the top-left corner of the state.
            renderer (Renderer): The renderer to use for drawing the state.
        """
        # Student-TODO: Implement the rendering of the quantum state.
        # If qubits are separable, render them individually.
        # If necessary, you may change the contract if this function to treat the given
        #   x-coordinate as the top-left corner of the state.
        renderer.draw_text(x, y, f"│{'0' * self.size}❭", text_align=TextAlign.center)
