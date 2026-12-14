import os
import pytest
from deepeval.test_case import LLMTestCase


def test_llm_testcase_structure():
    """Session 1 Offline Smoke Test: Verify DeepEval library & LLMTestCase initialization."""
    test_case = LLMTestCase(
        input="What is our return window?",
        actual_output="You can return items within 30 days of purchase.",
        expected_output="Returns are accepted within 30 days.",
        retrieval_context=["Policy: Customers may return any item within 30 days."],
    )
    assert test_case.input == "What is our return window?"
    assert len(test_case.retrieval_context) == 1


@pytest.mark.skipif(
    not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY", "").startswith("sk-your-"),
    reason="Skipping live LLM judge check until valid OPENAI_API_KEY is added to .env",
)
def test_deepeval_live_metric():
    """Live LLM-as-a-Judge check (runs automatically once OPENAI_API_KEY is set)."""
    from deepeval import assert_test
    from deepeval.metrics import AnswerRelevancyMetric

    metric = AnswerRelevancyMetric(threshold=0.7)
    test_case = LLMTestCase(
        input="How do I reset my password?",
        actual_output="Click 'Forgot Password' on the login screen and follow the email link.",
    )
    assert_test(test_case, [metric])
