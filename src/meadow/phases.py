"""Phase contracts and ordering for the turn pipeline."""

from __future__ import annotations

from enum import Enum, auto
from typing import Protocol, runtime_checkable

from meadow.world import PhaseResult, TurnContext
from meadow.world_state import WorldState


class PhaseName(Enum):
    """Tick phases, declared in execution order."""

    WEATHER = auto()
    FLOW = auto()
    LIGHT = auto()
    UPTAKE = auto()
    DEPLETION = auto()
    GROWTH = auto()


@runtime_checkable
class Phase(Protocol):
    @property
    def name(self) -> PhaseName: ...

    def execute(self, world: WorldState, ctx: TurnContext) -> PhaseResult: ...


class NoOpPhase:
    """Phase that changes nothing; holds the slot of an unimplemented phase."""

    def __init__(self, phase_name: PhaseName) -> None:
        self.name = phase_name

    def execute(self, world: WorldState, ctx: TurnContext) -> PhaseResult:
        return PhaseResult(phase_name=self.name.name)
