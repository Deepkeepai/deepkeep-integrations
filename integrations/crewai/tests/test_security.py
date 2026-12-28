from types import SimpleNamespace

import pytest

from crewai_deepkeep.client import DeepKeepDecision, decision_from_response
from crewai_deepkeep.guardrails import _guardrail_tuple
from crewai_deepkeep.hooks import DeepKeepHooks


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
    assert _guardrail_tuple("original secret", decision)[0] is False


@pytest.mark.parametrize("action", ["redact", "modify"])
def test_empty_replacement_is_valid(action):
    decision = decision_from_response({"verbosity": [{"details": {
        "guardrail_action": action, "modified": [{"content": ""}],
    }}]})
    assert decision.allowed and decision.should_replace
    assert _guardrail_tuple("secret", decision) == (True, "")


def test_constructed_incomplete_decision_blocks():
    assert _guardrail_tuple("secret", DeepKeepDecision(action="redact"))[0] is False


def test_explicit_empty_verbosity_still_allows():
    assert decision_from_response({"verbosity": []}).allowed


def test_one_valid_replacement_cannot_hide_an_incomplete_policy():
    decision = decision_from_response({"verbosity": [
        {"details": {"guardrail_action": "redact", "modified": [{"content": "safe"}]}},
        {"details": {"guardrail_action": "modify"}},
    ]})
    assert not decision.allowed


def test_hooks_block_ambiguous_history_replacement(monkeypatch):
    hooks = DeepKeepHooks(api_key="test", base_url="https://deepkeep.example", pre_model="test")
    hooks.client = SimpleNamespace(pre_decision=lambda **kwargs: DeepKeepDecision(action="redact", modified_content="safe"))
    def abort(reason):
        raise RuntimeError(reason)
    monkeypatch.setattr("crewai_deepkeep.hooks._raise_hook_aborted", abort)
    original = [{"role": "user", "content": "secret"}, {"role": "user", "content": "another"}]
    ctx = SimpleNamespace(messages=original)
    with pytest.raises(RuntimeError, match="Cannot safely map"):
        hooks.check_model_input(ctx)
    assert ctx.messages == original


def test_hooks_block_incomplete_decision_even_in_fail_open_mode(monkeypatch):
    hooks = DeepKeepHooks(api_key="test", base_url="https://deepkeep.example", pre_model="test", fail_closed=False)
    hooks.client = SimpleNamespace(pre_decision=lambda **kwargs: DeepKeepDecision(action="redact"))
    def abort(reason):
        raise RuntimeError(reason)
    monkeypatch.setattr("crewai_deepkeep.hooks._raise_hook_aborted", abort)
    with pytest.raises(RuntimeError, match="without valid modified"):
        hooks.check_model_input(SimpleNamespace(messages=[{"role": "user", "content": "secret"}]))
