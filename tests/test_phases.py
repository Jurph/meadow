"""Tests for phase contracts and ordering."""

from meadow.hex import HexGrid
from meadow.phases import NoOpPhase, Phase, PhaseName
from meadow.world import PhaseResult, TurnContext
from meadow.world_state import WorldState


class TestPhaseName:
    def test_phases_run_in_vision_doc_sequence(self):
        names = [p.name for p in PhaseName]
        assert names == ["WEATHER", "FLOW", "LIGHT", "UPTAKE", "DEPLETION", "GROWTH"]


class TestNoOpPhase:
    def test_satisfies_phase_protocol(self):
        phase = NoOpPhase(PhaseName.WEATHER)
        assert isinstance(phase, Phase)

    def test_execute_returns_phase_result(self):
        phase = NoOpPhase(PhaseName.FLOW)
        result = phase.execute(WorldState(HexGrid(2, 2)), TurnContext(tick=0, weather_seed=1))
        assert isinstance(result, PhaseResult)
        assert result.phase_name == "FLOW"

    def test_name_property_returns_assigned_name(self):
        phase = NoOpPhase(PhaseName.LIGHT)
        assert phase.name == PhaseName.LIGHT
