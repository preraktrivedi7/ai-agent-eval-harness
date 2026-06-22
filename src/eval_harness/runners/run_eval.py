import json
from argparse import ArgumentParser
from pathlib import Path

from eval_harness.config import get_config
from eval_harness.datasets import load_jsonl_dataset
from eval_harness.evaluators import DeterministicEvaluator
from eval_harness.model_clients import FakeModelClient
from eval_harness.model_clients.fake_client import QualityLevel
from eval_harness.schemas import EvalResult


def run_eval(
    dataset_path: str | Path | None = None,
    output_path: str | Path | None = None,
    quality: QualityLevel = "high",
) -> Path:
    config = get_config()
    dataset = (
        Path(dataset_path)
        if dataset_path
        else config.golden_dir / "filing_summaries.v1.jsonl"
    )
    output = (
        Path(output_path)
        if output_path
        else config.sample_runs_dir / "fake_eval_results.jsonl"
    )
    output.parent.mkdir(parents=True, exist_ok=True)

    examples = load_jsonl_dataset(dataset)
    client = FakeModelClient(quality=quality)
    evaluator = DeterministicEvaluator()

    with output.open("w", encoding="utf-8") as handle:
        for example in examples:
            model_output = client.generate(example)
            score = evaluator.score(example, model_output, client.name)
            result = EvalResult(
                example_id=example.id,
                task_type=example.task_type,
                model_name=client.name,
                output=model_output,
                score=score.score,
                passed=score.passed,
                required_facts_found=score.required_facts_found,
                required_facts_missing=score.required_facts_missing,
                prohibited_claims_found=score.prohibited_claims_found,
                metadata=score.details,
            )
            handle.write(json.dumps(result.model_dump(mode="json"), sort_keys=True) + "\n")

    return output


def build_parser() -> ArgumentParser:
    parser = ArgumentParser(description="Run the local fake evaluation workflow.")
    parser.add_argument(
        "--dataset",
        type=Path,
        default=None,
        help="Path to a JSONL golden dataset.",
    )
    parser.add_argument("--output", type=Path, default=None, help="Path for JSONL eval results.")
    parser.add_argument(
        "--quality",
        choices=["high", "medium", "low"],
        default="high",
        help="Fake model quality level.",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    output = run_eval(dataset_path=args.dataset, output_path=args.output, quality=args.quality)
    print(f"Wrote fake eval results to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
