"""This module contains all quantum gate definitions"""
import numpy as np
from enum import Enum, auto

# ── Helper ────────────────────────────────────────────────────────────────────

I = np.eye(2, dtype=complex)
PROJECTOR_0 = np.array([[1, 0], [0, 0]], dtype=complex)
PROJECTOR_1 = np.array([[0, 0], [0, 1]], dtype=complex)

# ── Pauli Gates ───────────────────────────────────────────────────────────────

X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)

# ── Hadamard ──────────────────────────────────────────────────────────────────

H = (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype=complex)

# ── Phase Gates ───────────────────────────────────────────────────────────────

S   = np.array([[1, 0], [0,  1j]], dtype=complex)
Sdg = np.array([[1, 0], [0, -1j]], dtype=complex)
T   = np.array([[1, 0], [0, (1 + 1j) / np.sqrt(2)]], dtype=complex)
Tdg = np.array([[1, 0], [0, (1 - 1j) / np.sqrt(2)]], dtype=complex)

# ── Other Gates ───────────────────────────────────────────────────────────────

SX  = 0.5 * np.array([[1 + 1j, 1 - 1j], [1 - 1j, 1 + 1j]], dtype=complex)
SXdg = 0.5 * np.array([[1 - 1j, 1 + 1j], [1 + 1j, 1 - 1j]], dtype=complex)
SY  = (1 / np.sqrt(2)) * np.array([[1, -1], [1,  1]], dtype=complex)
SYdg = (1 / np.sqrt(2)) * np.array([[1,  1], [-1, 1]], dtype=complex)

# ── Rotation Gates (parametrized) ─────────────────────────────────────────────

def rx(theta: float) -> np.ndarray:
    """Returns matrix for rotation around X-axis by angle theta."""
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    return np.array([[c, -1j * s], [-1j * s, c]], dtype=complex)

def ry(theta: float) -> np.ndarray:
    c, s = np.cos(theta / 2), np.sin(theta / 2)
    return np.array([[c, -s], [s, c]], dtype=complex)

def rz(theta: float) -> np.ndarray:
    mat = np.array([
        [np.exp(-1j * (theta / 2)), 0],
        [0, np.exp(1j * (theta / 2))]
    ], dtype=complex)
    return mat

# ── Look-Up ──────────────────────────────────────────────────────────

class SingleQubitGate(Enum):
    X = auto()
    Y = auto()
    Z = auto()
    H = auto()
    S = auto()
    Sdg = auto()
    T = auto()
    Tdg = auto()
    SX = auto()
    SXdg = auto()
    SY = auto()
    SYdg = auto()

SINGLE_QUBIT_MATRIX: dict[SingleQubitGate, np.ndarray] = {
    SingleQubitGate.X:    X,
    SingleQubitGate.Y:    Y,
    SingleQubitGate.Z:    Z,
    SingleQubitGate.H:    H,
    SingleQubitGate.S:    S,
    SingleQubitGate.Sdg:  Sdg,
    SingleQubitGate.T:    T,
    SingleQubitGate.Tdg:  Tdg,
    SingleQubitGate.SX:   SX,
    SingleQubitGate.SXdg: SXdg,
    SingleQubitGate.SY:   SY,
    SingleQubitGate.SYdg: SYdg,
}

# ── Initialize Initial States randomly ──────────────────────────────────────────────────────────
class InitialState(Enum):
    ZERO  = auto()  # |0>
    ONE   = auto()  # |1>
    PLUS  = auto()  # |+>
    MINUS = auto()  # |->
    PLUS_I  = auto()  # |i>  = SX|0>
    MINUS_I = auto()  # |-i> = SXdg|0>

INITIAL_STATE_GATES: dict[InitialState, list[SingleQubitGate]] = {
    InitialState.ZERO:    [],
    InitialState.ONE:     [SingleQubitGate.X],
    InitialState.PLUS:    [SingleQubitGate.H],
    InitialState.MINUS:   [SingleQubitGate.X, SingleQubitGate.H],
    InitialState.PLUS_I:  [SingleQubitGate.SX],
    InitialState.MINUS_I: [SingleQubitGate.SXdg],
}