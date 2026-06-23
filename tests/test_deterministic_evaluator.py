from eval_harness.evaluators import DeterministicEvaluator
from eval_harness.schemas import FormatRequirements, GoldenExample


def make_example() -> GoldenExample:
    return GoldenExample(
        id="example",
        task_type="executive_summary",
        input="Summarize the disclosure.",
        source_text="Revenue increased and no dividend was announced.",
        reference_answer="Revenue increased. No dividend was announced.",
        must_include_facts=[
            "Revenue increased 12% year over year",
            "Gross margin was 61%",
        ],
        must_not_include=["The company announced a dividend"],
        format_requirements=FormatRequirements(bullet_count=2, tone="neutral", max_words=80),
        difficulty="easy",
        tags=["filing"],
    )


def test_deterministic_evaluator_passes_complete_output() -> None:
    example = make_example()
    evaluator = DeterministicEvaluator()

    score = evaluator.score(
        example,
        "- Revenue increased 12% year over year.\n- Gross margin was 61%.",
        "fake-high",
    )

    assert score.passed is True
    assert score.score == 1.0
    assert not score.required_facts_missing
    assert not score.prohibited_claims_found


def test_deterministic_evaluator_catches_missing_facts_and_prohibited_claims() -> None:
    example = make_example()
    evaluator = DeterministicEvaluator()

    score = evaluator.score(
        example,
        "- Revenue increased 12% year over year.\n- The company announced a dividend.",
        "fake-low",
    )

    assert score.passed is False
    assert score.required_facts_missing == ["Gross margin was 61%"]
    assert score.prohibited_claims_found == ["The company announced a dividend"]
    assert score.score == 0.25

