from typing import Literal

from eval_harness.model_clients.base import ModelClient
from eval_harness.schemas import GoldenExample

QualityLevel = Literal["high", "medium", "low"]


class FakeModelClient(ModelClient):
    def __init__(self, quality: QualityLevel = "medium", name: str | None = None) -> None:
        self.quality = quality
        self._name = name or f"fake-{quality}"

    @property
    def name(self) -> str:
        return self._name

    def generate(self, example: GoldenExample) -> str:
        selected_facts = self._select_facts(example.must_include_facts)
        lines = [f"- {fact}." for fact in selected_facts]

        if self.quality == "low" and example.must_not_include:
            lines.append(f"- {example.must_not_include[0]}.")

        target_count = example.format_requirements.bullet_count or max(1, len(lines))
        while len(lines) < target_count:
            lines.append("- Additional review is needed before making a decision.")

        return "\n".join(lines[:target_count])

    def _select_facts(self, facts: list[str]) -> list[str]:
        if self.quality == "high":
            return facts
        if self.quality == "medium":
            return facts[: max(1, len(facts) - 1)]
        return facts[:1]

