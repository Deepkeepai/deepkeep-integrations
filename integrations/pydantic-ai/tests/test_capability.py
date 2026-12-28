import pytest

pytest.importorskip("pydantic_ai")

from pydantic_ai.messages import ModelRequest, ModelResponse, TextPart, ToolCallPart, UserPromptPart
from pydantic_ai.models import ModelRequestContext, ModelRequestParameters
from pydantic_ai.models.test import TestModel

from pydantic_ai_deepkeep import DeepKeepBlockedError, DeepKeepDecision, DeepKeepGuardrail


class FakeClient:
    def __init__(self, decision):
        self.decision = decision
        self.kwargs = None

    async def async_pre_decision(self, **kwargs):
        self.kwargs = kwargs
        return self.decision

    async def async_post_decision(self, **kwargs):
        self.kwargs = kwargs
        return self.decision


def guardrail_with(decision, *, pre_model="input-firewall", post_model="output-firewall"):
    guardrail = DeepKeepGuardrail(
        api_key="dk-test",
        base_url="https://deepkeep.example",
        pre_model=pre_model,
        post_model=post_model,
    )
    guardrail.client = FakeClient(decision)
    return guardrail


def request_context(content="hello"):
    return ModelRequestContext(
        model=TestModel(),
        messages=[ModelRequest(parts=[UserPromptPart(content)])],
        model_settings=None,
        model_request_parameters=ModelRequestParameters(),
    )


@pytest.mark.asyncio
async def test_before_model_request_replaces_redacted_input():
    guardrail = guardrail_with(DeepKeepDecision(action="redact", modified_content="safe"))

    updated = await guardrail.before_model_request(None, request_context("secret"))

    assert updated.messages[-1].parts[-1].content == "safe"
    assert guardrail.client.kwargs["model"] == "input-firewall"
    assert guardrail.client.kwargs["input"] == "secret"


@pytest.mark.asyncio
async def test_before_model_request_blocks_input():
    guardrail = guardrail_with(DeepKeepDecision(action="block", reason="blocked"))

    with pytest.raises(DeepKeepBlockedError) as exc_info:
        await guardrail.before_model_request(None, request_context("bad"))

    assert exc_info.value.phase == "pre"
    assert "blocked" in str(exc_info.value)


@pytest.mark.asyncio
async def test_after_model_request_replaces_redacted_output():
    guardrail = guardrail_with(DeepKeepDecision(action="modify", modified_content="safe output"))
    response = ModelResponse(parts=[TextPart("unsafe output")])

    updated = await guardrail.after_model_request(None, request_context=request_context(), response=response)

    assert updated.parts[-1].content == "safe output"
    assert guardrail.client.kwargs["model"] == "output-firewall"
    assert guardrail.client.kwargs["output"] == "unsafe output"


@pytest.mark.asyncio
@pytest.mark.parametrize("action", ["redact", "modify"])
@pytest.mark.parametrize("phase", ["pre", "post"])
async def test_empty_replacement_never_restores_original(action, phase):
    guardrail = guardrail_with(DeepKeepDecision(action=action, modified_content=""))
    if phase == "pre":
        original = request_context("secret")
        updated = await guardrail.before_model_request(None, original)
        assert updated.messages[0].parts[0].content == ""
        assert original.messages[0].parts[0].content == "secret"
    else:
        original = ModelResponse(parts=[TextPart("secret")])
        updated = await guardrail.after_model_request(None, request_context=request_context(), response=original)
        assert updated.parts[0].content == ""
        assert original.parts[0].content == "secret"


@pytest.mark.asyncio
@pytest.mark.parametrize("phase", ["pre", "post"])
async def test_missing_replacement_blocks_even_in_fail_open_mode(phase):
    guardrail = guardrail_with(DeepKeepDecision(action="redact"))
    guardrail.fail_closed = False
    with pytest.raises(DeepKeepBlockedError, match="without valid modified"):
        if phase == "pre":
            await guardrail.before_model_request(None, request_context("secret"))
        else:
            await guardrail.after_model_request(
                None, request_context=request_context(), response=ModelResponse(parts=[TextPart("secret")]),
            )


@pytest.mark.asyncio
@pytest.mark.parametrize("phase", ["pre", "post"])
async def test_aggregate_replacement_blocks_instead_of_retaining_original_parts(phase):
    guardrail = guardrail_with(DeepKeepDecision(action="redact", modified_content="safe"))
    with pytest.raises(DeepKeepBlockedError, match="Cannot safely map"):
        if phase == "pre":
            ctx = request_context("first secret")
            ctx.messages.append(ModelRequest(parts=[UserPromptPart("second secret")]))
            await guardrail.before_model_request(None, ctx)
        else:
            await guardrail.after_model_request(
                None, request_context=request_context(),
                response=ModelResponse(parts=[TextPart("first secret"), TextPart("second secret")]),
            )


@pytest.mark.asyncio
async def test_list_valued_prompt_replacement_blocks():
    guardrail = guardrail_with(DeepKeepDecision(action="redact", modified_content="safe"))
    with pytest.raises(DeepKeepBlockedError, match="Cannot safely map"):
        await guardrail.before_model_request(None, request_context(["first secret", "second secret"]))


@pytest.mark.asyncio
async def test_replacement_cannot_preserve_unmapped_tool_calls():
    guardrail = guardrail_with(DeepKeepDecision(action="redact", modified_content="safe"))
    with pytest.raises(DeepKeepBlockedError, match="Cannot safely map"):
        await guardrail.after_model_request(
            None, request_context=request_context(),
            response=ModelResponse(parts=[TextPart("secret"), ToolCallPart("synthetic", {"value": "secret"})]),
        )


@pytest.mark.asyncio
async def test_no_action_still_allows_multiple_parts():
    guardrail = guardrail_with(DeepKeepDecision())
    response = ModelResponse(parts=[TextPart("first"), TextPart("second")])
    assert await guardrail.after_model_request(
        None, request_context=request_context(), response=response,
    ) is response
