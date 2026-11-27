"""Tests for the turn pipeline orchestrator."""

import pytest

from meadow.hex import HexGrid
from meadow.phases import NoOpPhase, PhaseName
from meadow.sim import TurnPipeline
from meadow.world import TurnContext
from meadow.world_state import WorldState


def _all_noop_phases() -> dict[PhaseName, NoOpPhase]:
    return {name: NoOpPhase(name) for name in PhaseName}


class TestTurnPipeline:
    def test_missing_phase_raises(self):
        incomplete = {PhaseName.WEATHER: NoOpPhase(PhaseName.WEATHER)}
        with pytest.raises(ValueError, match="Missing phases"):
            TurnPipeline(incomplete)

    def test_run_tick_executes_each_phase_once_in_order(self):
        pipeline = TurnPipeline(_all_noop_phases())
        results = pipeline.run_tick(WorldState(HexGrid(3, 3)), TurnContext(tick=0, weather_seed=1))
        assert [r.phase_name for r in results] == [p.name for p in PhaseName]
        assert all(r.diagnostics is None for r in results)

    def test_pipeline_is_reusable_across_ticks(self):
        pipeline = TurnPipeline(_all_noop_phases())
        world = WorldState(HexGrid(3, 3))
        for tick in range(5):
            results = pipeline.run_tick(world, TurnContext(tick=tick, weather_seed=tick))
            assert len(results) == len(PhaseName)
