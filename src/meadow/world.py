"""World-layer contracts: the plant-facing read surface, turn context, phase results.

Plant rules (tropisms, uptake) read the world through WorldView. Phases write to
WorldState directly.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, runtime_checkable

from meadow.hex import Axial, HexCell

SIM_API_VERSION: int = 2


@dataclass(frozen=True)
class TurnContext:
    """Read-only snapshot passed to every phase in a tick."""

    tick: int
    weather_seed: int


@dataclass
class PhaseResult:
    """Returned by each phase for diagnostics and testing."""

    phase_name: str
    diagnostics: dict[str, float] | None = None


@runtime_checkable
class WorldView(Protocol):
    """Read surface exposed to plant rules."""

    def moisture_at(self, h: HexCell) -> float: ...
    def nutrients_at(self, h: HexCell) -> float: ...
    def light_at(self, h: HexCell) -> float: ...
    def occupant_id_at(self, col: Axial) -> int | None: ...
