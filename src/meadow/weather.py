"""Weather phase: generates moisture inputs each tick.

v1 simplification: uniform rainfall across the entire grid.
"""

from __future__ import annotations

from meadow.phases import PhaseName
from meadow.world import PhaseResult, TurnContext
from meadow.world_state import WorldState


class WeatherPhase:
    """Adds uniform rainfall to every tile each tick."""

    name = PhaseName.WEATHER

    def __init__(self, rainfall_per_tick: float = 1.0) -> None:
        self._rainfall = rainfall_per_tick

    def execute(self, world: WorldState, ctx: TurnContext) -> PhaseResult:
        world.moisture += self._rainfall
        total = self._rainfall * len(world.grid)
        return PhaseResult(
            phase_name=self.name.name,
            diagnostics={"rainfall_total": total},
        )
