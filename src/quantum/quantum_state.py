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

        Separable qubits are rendered individually (e.g. "│0❭ ⊗ │0❭").
        Non-separable qubits are rendered together (e.g. "│00❭").
        """
        if self.size == 0:
            return "│⟩"

        partitions = self._get_separable_partitions()
        partition_strings = []

        for part in partitions:
            if len(part) == 1:
                target_qubit = part[0]
                nonzero_idx = np.argmax(np.abs(self.state) > 1e-9)
                basis_str = format(nonzero_idx, f'0{self.size}b')
                bit_val = basis_str[target_qubit]
                mask = 1 << (self.size - 1 - target_qubit)
                partner_idx = nonzero_idx ^ mask

                if np.abs(self.state[partner_idx]) > 1e-9:
                    amp0 = self.state[nonzero_idx if bit_val == '0' else partner_idx]
                    amp1 = self.state[partner_idx if bit_val == '0' else nonzero_idx]

                    norm = np.sqrt(np.abs(amp0) ** 2 + np.abs(amp1) ** 2)
                    amp0, amp1 = amp0 / norm, amp1 / norm

                    def format_amp(c):
                        if np.isclose(c.imag, 0.0):
                            return f"{c.real:.{precision}f}" if not np.isclose(np.abs(c.real), 1.0) else (
                                "" if c.real > 0 else "-")
                        return f"({c.real:.{precision}f} + {c.imag:.{precision}f}j)"

                    part_str = f"({format_amp(amp0)}│0❭ + {format_amp(amp1)}│1❭)"
                else:
                    part_str = f"│{bit_val}❭"

                partition_strings.append(part_str)
            else:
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

                    global_basis = format(i, f'0{self.size}b')
                    local_basis = "".join([global_basis[idx] for idx in part])
                    terms.append(f"{amp_str}│{local_basis}❭")

                block_str = ""
                for j, term in enumerate(terms):
                    if j == 0:
                        block_str += term
                    else:
                        if term.startswith("-"):
                            block_str += f" - {term[1:]}"
                        else:
                            block_str += f" + {term}"

                partition_strings.append(f"({block_str})" if len(terms) > 1 else block_str)

        return " ⊗ ".join(partition_strings)

    def __str__(self) -> str:
        """Allows printing the state directly using print(quantum_state)"""
        return self.to_dirac_string()

    def _get_separable_partitions(self) -> list[list[int]]:
        """Finds groups of qubits that are entangled with each other by
        factoring out separable single qubits from left to right.
        """
        if self.size == 0:
            return []

        remaining_qubits = list(range(self.size))
        partitions = []

        current_state = self.state.copy()

        while remaining_qubits:
            q = remaining_qubits[0]

            if len(remaining_qubits) == 1:
                partitions.append([q])
                break

            matrix_2d = current_state.reshape(2, -1)
            s = np.linalg.svd(matrix_2d, compute_uv=False)

            if np.sum(s > 1e-9) == 1:
                partitions.append([q])
                remaining_qubits.pop(0)
                row0_norm = np.linalg.norm(matrix_2d[0])
                if row0_norm > 1e-9:
                    current_state = matrix_2d[0] / row0_norm
                else:
                    current_state = matrix_2d[1] / np.linalg.norm(matrix_2d[1])
            else:
                partitions.append(list(remaining_qubits))
                break

        return partitions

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
