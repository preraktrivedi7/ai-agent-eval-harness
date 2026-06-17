import re

from eval_harness.evaluators.base import Evaluator
from eval_harness.schemas import DeterministicScore, GoldenExample


def normalize_text(value: str) -> str:
    value = value.lower()
    value = re.sub(r"[^a-z0-9.%$]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


class DeterministicEvaluator(Evaluator):
    def score(self, example: GoldenExample, output: str, model_name: str) -> DeterministicScore:
        normalized_output = normalize_text(output)

        found = [
            fact
            for fact in example.must_include_facts
            if normalize_text(fact) in normalized_output
        ]
        missing = [fact for fact in example.must_include_facts if fact not in found]
        prohibited = [
            claim
            for claim in example.must_not_include
            if normalize_text(claim) in normalized_output
        ]

        coverage = len(found) / len(example.must_include_facts)
        violation_penalty = min(1.0, len(prohibited) * 0.25)
        score = round(max(0.0, coverage - violation_penalty), 4)

        return DeterministicScore(
            example_id=example.id,
            model_name=model_name,
            score=score,
            passed=not missing and not prohibited,
            required_facts_found=found,
            required_facts_missing=missing,
            prohibited_claims_found=prohibited,
            details={
                "required_fact_coverage": round(coverage, 4),
                "prohibited_claim_penalty": violation_penalty,
            },
        )

