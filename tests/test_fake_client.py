from eval_harness.model_clients import FakeModelClient
from eval_harness.schemas import FormatRequirements, GoldenExample


def make_example() -> GoldenExample:
    return GoldenExample(
        id="example",
        task_type="executive_summary",
        input="Summarize the disclosure.",
        source_text="Revenue increased and concentration risk remains.",
        reference_answer="Revenue increased. Customer concentration risk remains.",
        must_include_facts=[
            "Revenue increased 12% year over year",
            "Top customers represented 30% of revenue",
        ],
        must_not_include=["The company announced a dividend"],
        format_requirements=FormatRequirements(bullet_count=3, tone="neutral", max_words=100),
        difficulty="easy",
        tags=["filing"],
    )


def test_fake_model_client_returns_deterministic_output() -> None:
    example = make_example()
    client = FakeModelClient(quality="high")

    assert client.generate(example) == client.generate(example)


def test_fake_model_quality_levels_are_distinct() -> None:
    example = make_example()

    high_output = FakeModelClient(quality="high").generate(example)
    low_output = FakeModelClient(quality="low").generate(example)

    assert "Top customers represented 30% of revenue" in high_output
    assert "The company announced a dividend" in low_output

