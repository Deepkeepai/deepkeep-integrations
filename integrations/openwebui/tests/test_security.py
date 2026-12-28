import pytest

from deepkeep_openwebui_filter import DeepKeepDecision, Filter, _decision_from_response


@pytest.mark.parametrize("result", [
    None, [], {}, {"verbosity": None}, {"verbosity": {}},
    {"verbosity": [None]}, {"verbosity": [{"details": None}]},
])
def test_malformed_response_blocks(result):
    assert _decision_from_response(result).action == "block"


@pytest.mark.parametrize("action", ["redact", "modify"])
@pytest.mark.parametrize("modified", [None, [], {}, [{"content": None}], [{"content": 123}]])
def test_invalid_replacement_blocks_even_with_echoed_input(action, modified):
    decision = _decision_from_response({
        "verbosity": [{"details": {"guardrail_action": action, "modified": modified}}],
        "inputs": [{"content": "original secret"}],
    })
    assert decision.action == "block"


@pytest.mark.asyncio
@pytest.mark.parametrize("phase", ["inlet", "outlet"])
@pytest.mark.parametrize("fail_mode", ["fail_closed", "fail_open"])
async def test_incomplete_redaction_never_passes_original(phase, fail_mode):
    instance = Filter()
    instance.valves.PRE_MODEL = "pre"
    instance.valves.POST_MODEL = "post"
    instance.valves.FAIL_MODE = fail_mode
    async def moderate(**kwargs):
        return DeepKeepDecision(action="redact")
    instance._moderate = moderate
    body = {"messages": [{"role": "user" if phase == "inlet" else "assistant", "content": "secret"}]}
    if phase == "inlet":
        with pytest.raises(Exception, match=instance.valves.BLOCK_MESSAGE):
            await instance.inlet(body)
    else:
        result = await instance.outlet(body)
        assert result["messages"][0]["content"] == instance.valves.BLOCK_MESSAGE


@pytest.mark.asyncio
@pytest.mark.parametrize("phase", ["inlet", "outlet"])
async def test_empty_replacement_is_applied(phase):
    instance = Filter()
    instance.valves.PRE_MODEL = "pre"
    instance.valves.POST_MODEL = "post"
    async def moderate(**kwargs):
        return _decision_from_response({"verbosity": [{"details": {
            "guardrail_action": "redact", "modified": [{"content": ""}],
        }}]})
    instance._moderate = moderate
    body = {"messages": [{"role": "user" if phase == "inlet" else "assistant", "content": "secret"}]}
    result = await getattr(instance, phase)(body)
    assert result["messages"][0]["content"] == ""


def test_explicit_empty_verbosity_still_allows():
    assert _decision_from_response({"verbosity": []}).action is None
