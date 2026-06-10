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

SX = 0.5 * np.array([
    [1 + 1j, 1 - 1j],
    [1 - 1j, 1 + 1j]
], dtype=complex)

SXdg = 0.5 * np.array([
    [1 - 1j, 1 + 1j],
    [1 + 1j, 1 - 1j]
], dtype=complex)

# S = SZ
S = np.array([
    [1, 0],
    [0, 1j]
], dtype=complex)

Sdg = np.array([
    [1, 0],
    [0, -1j]
], dtype=complex)

SY = 1/np.sqrt(2) * np.array([
    [1, -1],
    [1,  1]
], dtype=complex)

SYdg = 1/np.sqrt(2) * np.array([
    [1,  1],
    [-1, 1]
], dtype=complex)

T = np.array([
    [1, 0],
    [0, (1 + 1j) / np.sqrt(2)]
], dtype=complex)

Tdg = np.array([
    [1, 0],
    [0, (1 - 1j) / np.sqrt(2)]
], dtype=complex)

# CZ,CS ??


class SingleQubitGate(Enum):
    X = auto()
    Y = auto()
    Z = auto()
    H = auto()
    SX = auto()
    SXdg = auto()
    S = auto()
    Sdg = auto()
    SY = auto()
    SYdg = auto()
    T = auto()
    Tdg = auto()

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

    def to_dirac_string(self, precision: int = 4) -> str:
        """Returns a string representation of the quantum state in Dirac notation.

        Args:
            precision (int): Number of decimal places for the amplitudes.
        """
        if self.size == 0:
            return "|⟩"

        terms = []
        for i in range(2 ** self.size):
            amplitude = self.state[i]

            if np.isclose(np.abs(amplitude), 0.0):
                continue

            if np.isclose(amplitude.imag, 0.0):
                real_val = amplitude.real
                if np.isclose(real_val, 1.0):
                    amp_str = ""
                elif np.isclose(real_val, -1.0):
                    amp_str = "-"
                else:
                    amp_str = f"{real_val:.{precision}f}"
            elif np.isclose(amplitude.real, 0.0):
                imag_val = amplitude.imag
                if np.isclose(imag_val, 1.0):
                    amp_str = "j"
                elif np.isclose(imag_val, -1.0):
                    amp_str = "-j"
                else:
                    amp_str = f"{imag_val:.{precision}f}j"
            else:
                amp_str = f"({amplitude.real:.{precision}f} + {amplitude.imag:.{precision}f}j)"

            basis_str = format(i, f'0{self.size}b')
            terms.append(f"{amp_str}|{basis_str}⟩")

        if not terms:
            return "0"

        result = ""
        for i, term in enumerate(terms):
            if i == 0:
                result += term
            else:
                if term.startswith("-"):
                    result += f" - {term[1:]}"
                else:
                    result += f" + {term}"
        return result

    def __str__(self) -> str:
        """Allows printing the state directly using print(quantum_state)"""
        return self.to_dirac_string()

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
        """Measures one qubit.
        
        If measured 1, remove qubit and collapse and renormalize state vector,
        if measured 0, renormalize state vector.
        https://quantumcomputing.stackexchange.com/questions/1206/how-does-measurement-of-one-qubit-affect-the-others
        
        Args:
            target (int): targeted qubit

        Returns:
            bool: True if measured in 1 state else False 
        """
        # Create mask which filters all indices in state vector where state of target is 1
        mask_1 = (np.arange(2**self.size) >> (self.size - 1 - target)) & 1
        prob_one = np.sum(np.abs(self.state[mask_1 == 1])**2)
        prob_one = np.clip(prob_one, 0.0, 1.0) # prevent float precision shift that causes crash
        prob_zero = 1.0 - prob_one
        probabilites = [prob_zero, prob_one]

        # Measure qubit and return 0 or 1 
        measured_1 = np.random.choice(np.arange(0, 2), p=probabilites) == 1
        self._renormalize_state_vector(mask_1, prob_one, measured_1)
        return measured_1


    def _renormalize_state_vector(self, mask_1_idc: np.ndarray , prob_1: float, measured_1: bool) -> None:
        """Renormalizes the state vector after measurement depending on the measurement outcome. 

        If the measured outcome was 1, the qubit is removed from the statevector.
        
        Args:
            mask_1_idc (np.ndarray): Indices of statevector where measured qubit in state 1
            prob_1 (float): Probablity that qubit is measured in state 1
            measured_1 (bool): True if qubit was measured in state 1 else False
        """
        if not measured_1:
            if (1 - prob_1) > 0.0: # To catch some floating point errors where we would divide by 0
                # Renormalize remaining states 
                self.state[mask_1_idc == 0] /= np.sqrt(1 - prob_1)
            # If 0 measured set amplitude of all states where qubit is 1 to zero
            self.state[mask_1_idc == 1] = 0
        
        else:
            if prob_1 > 0:
                self.state[mask_1_idc == 1] /= np.sqrt(prob_1)
            self.state[mask_1_idc == 0] = 0
            
            # Remove qubit if measured in 1 (= enemy defeated) and reduce statevector
            self.state = self.state[mask_1_idc == 1]
            self.size = self.size - 1
        assert(self._is_normalized() == True)


    def _is_normalized(self) -> bool:
        """Check if state vector is normalized.

        Returns:
            bool: True if state vector normalized else False
        """
        if self.size == 0:
            return True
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
        # x-coordinate as the top-left corner of the state.
        renderer.draw_text(x, y, self.__str__(), text_align=TextAlign.center)
