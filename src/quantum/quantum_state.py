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

# Helper
I = np.eye(2, dtype=complex)



# Single Qubit Gates
X = np.array([
    [0,1],
    [1,0]
], dtype=complex)

Y = np.array([
    [0, -1j],
    [1j, 0]
], dtype=complex)

Z = np.array([
    [1,0],
    [0,-1]
], dtype=complex)

H = (1 / np.sqrt(2)) * np.array([
    [1,1],
    [1,-1]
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
        # Start in state |00...0>
        self.state[0] = 1     

    def apply_single_qubit_gate(self, gate: SingleQubitGate, target: int) -> None:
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
