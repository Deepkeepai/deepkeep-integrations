import pytest

from agno.exceptions import InputCheckError, OutputCheckError
from agno.run.agent import RunInput, RunOutput
from agno_deepkeep import DeepKeepDecision, decision_from_response
from agno_deepkeep.guardrails import _apply_input_decision, _apply_output_decision


@pytest.mark.parametrize("result", [
    None, [], {}, {"verbosity": None}, {"verbosity": {}},
    {"verbosity": [None]}, {"verbosity": [{"details": None}]},
])
def test_malformed_response_blocks(result):
    assert not decision_from_response(result).allowed


@pytest.mark.parametrize("action", ["redact", "modify"])
@pytest.mark.parametrize("modified", [None, [], {}, [{"content": None}], [{"content": 123}]])
def test_invalid_replacement_blocks_even_with_echoed_input(action, modified):
    decision = decision_from_response({
        "verbosity": [{"details": {"guardrail_action": action, "modified": modified}}],
        "inputs": [{"content": "original secret"}],
    })
    assert not decision.allowed


@pytest.mark.parametrize("action", ["redact", "modify"])
def test_empty_replacement_is_valid(action):
    decision = decision_from_response({"verbosity": [{"details": {
        "guardrail_action": action, "modified": [{"content": ""}],
    }}]})
    assert decision.allowed and decision.should_replace
    run_input = RunInput(input_content="secret")
    run_output = RunOutput(content="secret")
    _apply_input_decision(run_input, decision)
    _apply_output_decision(run_output, decision)
    assert run_input.input_content == run_output.content == ""


def test_constructed_incomplete_decision_blocks_both_boundaries():
    decision = DeepKeepDecision(action="redact")
    with pytest.raises(InputCheckError):
        _apply_input_decision(RunInput(input_content="secret"), decision)
    with pytest.raises(OutputCheckError):
        _apply_output_decision(RunOutput(content="secret"), decision)


def test_explicit_empty_verbosity_still_allows():
    assert decision_from_response({"verbosity": []}).allowed


def test_one_valid_replacement_cannot_hide_an_incomplete_policy():
    decision = decision_from_response({"verbosity": [
        {"details": {"guardrail_action": "redact", "modified": [{"content": "safe"}]}},
        {"details": {"guardrail_action": "modify"}},
    ]})
    assert not decision.allowed
